<?php

namespace App\Http\Controllers\Admin;

use App\Http\Controllers\Controller;
use App\Models\MarketingAutomationLog;
use App\Services\MarketingAutomationService;
use Illuminate\Http\Request;

class AutomationController extends Controller
{
    public function index(Request $request)
    {
        $query = MarketingAutomationLog::with('user')->latest();
        if ($request->filled('status')) $query->where('status', $request->status);
        if ($request->filled('type')) $query->where('automation_type', $request->type);
        if ($request->filled('date')) $query->whereDate('created_at', $request->date);
        if ($request->filled('customer')) $query->whereHas('user', fn ($q) => $q->where('name', 'like', '%'.$request->customer.'%')->orWhere('email', 'like', '%'.$request->customer.'%'));
        $logs = $query->paginate(20)->withQueryString();
        $summary = MarketingAutomationLog::selectRaw('status, COUNT(*) as total')->groupBy('status')->pluck('total', 'status');
        return $request->wantsJson() ? response()->json(compact('logs', 'summary')) : view('admin.automation.index', compact('logs', 'summary'));
    }

    public function run(Request $request, MarketingAutomationService $service)
    {
        $summary = $service->runAbandonedCart();
        return $request->wantsJson() ? response()->json(['summary' => $summary]) : back()->with('success', __('messages.automation.completed', $summary));
    }
}
