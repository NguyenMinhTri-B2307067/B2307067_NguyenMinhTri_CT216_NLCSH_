<?php

namespace App\Http\Controllers;

use App\Models\User;
use App\Services\EmailService;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Auth;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Hash;
use Illuminate\Support\Str;

class AuthController extends Controller
{
    public function loginForm() { return view('auth.login'); }
    public function registerForm() { return view('auth.register'); }
    public function forgotForm() { return view('auth.forgot-password'); }
    public function resetForm(Request $request) { return view('auth.reset-password', ['token' => $request->token, 'email' => $request->email]); }

    public function register(Request $request, EmailService $emails)
    {
        $data = $request->validate([
            'name' => ['required', 'string', 'max:100'], 'email' => ['required', 'email', 'max:255', 'unique:users,email'],
            'phone' => ['nullable', 'string', 'max:30'], 'password' => ['required', 'string', 'min:8', 'confirmed'],
            'preferred_language' => ['nullable', 'in:vi,en'],
        ]);
        $user = User::create([...$data, 'role' => 'CUSTOMER', 'preferred_language' => $data['preferred_language'] ?? 'vi']);
        Auth::login($user);
        $request->session()->regenerate();
        $emails->sendWelcome($user);
        return $request->wantsJson() ? response()->json(['user' => $user], 201) : redirect()->route('home')->with('success', __('messages.auth.registered'));
    }

    public function login(Request $request)
    {
        $credentials = $request->validate(['email' => ['required', 'email'], 'password' => ['required', 'string']]);
        if (!Auth::attempt($credentials, $request->boolean('remember'))) {
            return $request->wantsJson()
                ? response()->json(['message' => __('messages.auth.invalid')], 422)
                : back()->withErrors(['email' => __('messages.auth.invalid')])->onlyInput('email');
        }

        $request->session()->regenerate();
        $target = $request->user()->isAdmin() ? route('admin.dashboard') : route('home');
        return $request->wantsJson() ? response()->json(['user' => $request->user()]) : redirect()->intended($target);
    }

    public function logout(Request $request)
    {
        Auth::logout();
        $request->session()->invalidate();
        $request->session()->regenerateToken();
        return $request->wantsJson() ? response()->json(['message' => 'OK']) : redirect()->route('home');
    }

    public function me(Request $request) { return response()->json(['user' => $request->user()]); }

    public function forgot(Request $request, EmailService $emails)
    {
        $request->validate(['email' => ['required', 'email']]);
        if ($user = User::where('email', $request->email)->first()) {
            $token = Str::random(64);
            DB::table('password_reset_tokens')->updateOrInsert(['email' => $user->email], ['token' => Hash::make($token), 'created_at' => now()]);
            $emails->sendPasswordReset($user, route('password.reset.form', ['token' => $token, 'email' => $user->email]));
        }
        $message = __('messages.auth.reset_sent');
        return $request->wantsJson() ? response()->json(['message' => $message]) : back()->with('success', $message);
    }

    public function reset(Request $request)
    {
        $data = $request->validate(['email' => ['required', 'email'], 'token' => ['required'], 'password' => ['required', 'min:8', 'confirmed']]);
        $record = DB::table('password_reset_tokens')->where('email', $data['email'])->first();
        if (!$record || !Hash::check($data['token'], $record->token) || now()->diffInMinutes($record->created_at) > 60) {
            return back()->withErrors(['email' => __('messages.auth.invalid_reset')]);
        }
        User::where('email', $data['email'])->update(['password' => Hash::make($data['password'])]);
        DB::table('password_reset_tokens')->where('email', $data['email'])->delete();
        return $request->wantsJson() ? response()->json(['message' => __('messages.auth.reset_done')]) : redirect()->route('login')->with('success', __('messages.auth.reset_done'));
    }
}
