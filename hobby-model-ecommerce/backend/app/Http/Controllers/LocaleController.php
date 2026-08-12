<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;

class LocaleController extends Controller
{
    public function update(Request $request)
    {
        $data = $request->validate(['language' => ['required', 'in:vi,en']]);
        $request->session()->put('locale', $data['language']);
        if ($request->user()) $request->user()->update(['preferred_language' => $data['language']]);
        return response()->json(['language' => $data['language']]);
    }
}
