<?php

namespace App\Http\Controllers\Admin;

use App\Http\Controllers\Controller;
use App\Models\MarketingAutomationLog;
use App\Models\Order;
use App\Models\Product;
use App\Models\User;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\DB;

class DashboardController extends Controller
{
    public function index(Request $request)
    {
        $metrics = [
            'revenue' => (float) Order::where('status', 'COMPLETED')->sum('total'),
            'orders' => Order::count(), 'customers' => User::whereRaw('UPPER(role) = ?', ['CUSTOMER'])->count(),
            'products' => Product::where('catalog_status', 'ACTIVE')->count(),
            'automation_success' => MarketingAutomationLog::where('status', 'SUCCESS')->count(),
        ];
        $recentOrders = Order::with('user')->latest()->take(8)->get();
        $statusChart = Order::select('status', DB::raw('COUNT(*) as total'))->groupBy('status')->pluck('total', 'status');
        return $request->wantsJson() ? response()->json(compact('metrics', 'recentOrders', 'statusChart')) : view('admin.dashboard', compact('metrics', 'recentOrders', 'statusChart'));
    }
}
