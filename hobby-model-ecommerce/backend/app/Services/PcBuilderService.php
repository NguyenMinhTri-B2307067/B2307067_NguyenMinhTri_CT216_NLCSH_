<?php

namespace App\Services;

use App\Models\Product;
use App\Models\User;
use Illuminate\Support\Collection;
use Illuminate\Support\Facades\DB;
use Illuminate\Validation\ValidationException;

class PcBuilderService
{
    public const COMPONENTS = [
        'cpu' => ['icon' => 'bi-cpu', 'required' => true],
        'motherboard' => ['icon' => 'bi-motherboard', 'required' => true],
        'ram' => ['icon' => 'bi-memory', 'required' => true],
        'gpu' => ['icon' => 'bi-gpu-card', 'required' => true],
        'storage' => ['icon' => 'bi-device-ssd', 'required' => true],
        'psu' => ['icon' => 'bi-plug', 'required' => true],
        'case' => ['icon' => 'bi-pc-display', 'required' => true],
        'cooler' => ['icon' => 'bi-fan', 'required' => false],
    ];

    public function availableComponents(): Collection
    {
        return Product::query()
            ->with(['brand', 'category'])
            ->whereIn('component_type', array_keys(self::COMPONENTS))
            ->where('catalog_status', 'ACTIVE')
            ->where('stock_quantity', '>', 0)
            ->orderBy('price')
            ->get()
            ->groupBy('component_type');
    }

    public function selectedProducts(array $componentIds): Collection
    {
        $ids = collect($componentIds)->filter(fn ($id) => filled($id))->map(fn ($id) => (int) $id);

        return Product::query()
            ->with(['brand', 'category'])
            ->whereIn('id', $ids)
            ->get()
            ->keyBy('component_type');
    }

    public function analyse(Collection $selected): array
    {
        $issues = collect();
        $missing = collect(self::COMPONENTS)
            ->filter(fn (array $meta) => $meta['required'])
            ->keys()
            ->reject(fn (string $type) => $selected->has($type))
            ->values();

        $cpu = $selected->get('cpu');
        $motherboard = $selected->get('motherboard');
        $ram = $selected->get('ram');
        $gpu = $selected->get('gpu');
        $psu = $selected->get('psu');
        $case = $selected->get('case');
        $cooler = $selected->get('cooler');

        if ($cpu && $motherboard && $cpu->socket !== $motherboard->socket) {
            $issues->push($this->issue('socket_mismatch', ['cpu' => $cpu->socket, 'motherboard' => $motherboard->socket]));
        }
        if ($ram && $motherboard && $ram->memory_type !== $motherboard->memory_type) {
            $issues->push($this->issue('memory_mismatch', ['ram' => $ram->memory_type, 'motherboard' => $motherboard->memory_type]));
        }
        if ($motherboard && $case && ! $this->supports($case, 'supported_form_factors', $motherboard->form_factor)) {
            $issues->push($this->issue('case_form_factor', ['form_factor' => $motherboard->form_factor]));
        }
        if ($gpu && $case && $gpu->length_mm && $case->max_gpu_length_mm && $gpu->length_mm > $case->max_gpu_length_mm) {
            $issues->push($this->issue('gpu_too_long', ['gpu' => $gpu->length_mm, 'case' => $case->max_gpu_length_mm]));
        }
        if ($cooler && $cpu && ! $this->supports($cooler, 'supported_sockets', $cpu->socket)) {
            $issues->push($this->issue('cooler_socket', ['socket' => $cpu->socket]));
        }

        $requiredWattage = $this->requiredWattage($selected);
        if ($psu && $psu->wattage && $psu->wattage < $requiredWattage) {
            $issues->push($this->issue('psu_too_weak', ['actual' => $psu->wattage, 'required' => $requiredWattage]));
        }

        return [
            'compatible' => $issues->isEmpty(),
            'complete' => $missing->isEmpty(),
            'issues' => $issues,
            'missing' => $missing,
            'required_wattage' => $requiredWattage,
            'total' => (float) $selected->sum(fn (Product $product) => $product->current_price),
            'selected_count' => $selected->count(),
            'required_count' => collect(self::COMPONENTS)->where('required', true)->count(),
        ];
    }

    public function addBuildToCart(User $user, array $componentIds, CartService $cartService): void
    {
        $selected = $this->selectedProducts($componentIds);
        $analysis = $this->analyse($selected);

        if (! $analysis['complete']) {
            throw ValidationException::withMessages(['components' => __('messages.builder.errors.incomplete')]);
        }
        if (! $analysis['compatible']) {
            throw ValidationException::withMessages(['components' => __('messages.builder.errors.incompatible')]);
        }
        if ($selected->contains(fn (Product $product) => $product->catalog_status !== 'ACTIVE' || $product->stock_quantity < 1)) {
            throw ValidationException::withMessages(['components' => __('messages.builder.errors.unavailable')]);
        }

        DB::transaction(function () use ($selected, $user, $cartService) {
            $selected->each(fn (Product $product) => $cartService->add($user, $product, 1));
        });
    }

    private function requiredWattage(Collection $selected): int
    {
        $gpu = $selected->get('gpu');
        if ($gpu?->recommended_psu_wattage) {
            return (int) $gpu->recommended_psu_wattage;
        }

        return max(300, (int) (($selected->get('cpu')?->tdp_wattage ?? 65) + ($gpu?->tdp_wattage ?? 150) + 150));
    }

    private function supports(Product $product, string $key, ?string $value): bool
    {
        if (! $value) {
            return true;
        }

        $supported = $product->getTechnicalSpec($key, []);

        return is_array($supported) && in_array($value, $supported, true);
    }

    private function issue(string $code, array $values): array
    {
        return ['code' => $code, 'message' => __('messages.builder.compatibility.'.$code, $values)];
    }
}
