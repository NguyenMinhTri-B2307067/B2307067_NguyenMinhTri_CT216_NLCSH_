<?php

namespace App\Http\Controllers\Admin;

use App\Http\Controllers\Controller;
use App\Models\User;
use App\Services\CRMService;
use Illuminate\Http\Request;

class CustomerController extends Controller
{
    public function index(Request $request, CRMService $crm)
    {
        $query = User::whereRaw('UPPER(role) = ?', ['CUSTOMER'])->withCount('orders')->latest();
        if ($request->filled('search')) $query->where(fn ($q) => $q->where('name', 'like', '%'.$request->search.'%')->orWhere('email', 'like', '%'.$request->search.'%')->orWhere('phone', 'like', '%'.$request->search.'%'));
        $customers = $query->paginate(15)->withQueryString();
        $customers->getCollection()->transform(function (User $customer) use ($crm) {
            $metrics = $crm->customer360($customer);
            $customer->crm = collect($metrics)->except(['orders', 'points'])->all();
            return $customer;
        });
        return $request->wantsJson() ? response()->json($customers) : view('admin.customers.index', compact('customers'));
    }

    public function show(Request $request, User $customer, CRMService $crm)
    {
        abort_if($customer->isAdmin(), 404);
        $metrics = $crm->customer360($customer);
        return $request->wantsJson() ? response()->json(['customer' => $customer, 'metrics' => $metrics]) : view('admin.customers.show', compact('customer', 'metrics'));
    }

    public function orders(User $customer) { return response()->json($customer->orders()->with('items')->latest()->paginate(15)); }
    public function points(User $customer) { return response()->json($customer->pointTransactions()->latest()->paginate(25)); }
}
