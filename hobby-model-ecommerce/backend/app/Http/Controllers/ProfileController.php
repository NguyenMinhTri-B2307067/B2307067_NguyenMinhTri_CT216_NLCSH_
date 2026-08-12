<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Hash;

class ProfileController extends Controller
{
    public function show(Request $request)
    {
        $user = $request->user()->load('pointTransactions.order');
        return $request->wantsJson() ? response()->json(['user' => $user]) : view('profile.show', compact('user'));
    }

    public function update(Request $request)
    {
        $data = $request->validate(['name' => ['required', 'string', 'max:100'], 'phone' => ['nullable', 'string', 'max:30'], 'address' => ['nullable', 'string', 'max:1000']]);
        $request->user()->update($data);
        return $request->wantsJson() ? response()->json(['user' => $request->user()->fresh()]) : back()->with('success', __('messages.profile.updated'));
    }

    public function password(Request $request)
    {
        $data = $request->validate(['current_password' => ['required', 'current_password'], 'password' => ['required', 'min:8', 'confirmed']]);
        $request->user()->update(['password' => Hash::make($data['password'])]);
        return $request->wantsJson() ? response()->json(['message' => __('messages.profile.password_updated')]) : back()->with('success', __('messages.profile.password_updated'));
    }

    public function language(Request $request)
    {
        $data = $request->validate(['language' => ['required', 'in:vi,en']]);
        $request->user()->update(['preferred_language' => $data['language']]);
        $request->session()->put('locale', $data['language']);
        return response()->json(['language' => $data['language']]);
    }
}
