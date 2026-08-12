<?php

namespace Tests\Feature;

use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\Hash;
use Illuminate\Support\Facades\Mail;
use Tests\TestCase;

class AuthTest extends TestCase
{
    use RefreshDatabase;

    protected function setUp(): void
    {
        parent::setUp();
        Mail::fake();
    }

    public function test_customer_can_register_and_password_is_hashed(): void
    {
        $response = $this->postJson('/api/auth/register', [
            'name' => 'Minh Tri', 'email' => 'tri@example.com', 'phone' => '0909000000',
            'password' => 'Secure@123', 'password_confirmation' => 'Secure@123', 'preferred_language' => 'en',
        ]);
        $response->assertCreated()->assertJsonPath('user.email', 'tri@example.com')->assertJsonMissingPath('user.password');
        $user = User::where('email', 'tri@example.com')->firstOrFail();
        $this->assertTrue(Hash::check('Secure@123', $user->password));
        $this->assertSame('CUSTOMER', $user->role);
    }

    public function test_duplicate_email_and_invalid_login_are_rejected(): void
    {
        User::factory()->create(['email' => 'used@example.com']);
        $this->postJson('/api/auth/register', ['name' => 'A', 'email' => 'used@example.com', 'password' => 'password', 'password_confirmation' => 'password'])->assertUnprocessable();
        $this->postJson('/api/auth/login', ['email' => 'used@example.com', 'password' => 'wrong-password'])->assertUnprocessable();
    }

    public function test_login_protected_routes_admin_authorization_and_language_update(): void
    {
        $customer = User::factory()->create(['email' => 'customer@test.com', 'password' => Hash::make('password123'), 'role' => 'CUSTOMER']);
        $this->get('/profile')->assertRedirect('/login');
        $this->postJson('/api/auth/login', ['email' => 'customer@test.com', 'password' => 'password123'])->assertOk();
        $this->getJson('/api/auth/me')->assertOk()->assertJsonPath('user.email', 'customer@test.com');
        $this->get('/admin')->assertForbidden();
        $this->patchJson('/api/profile/language', ['language' => 'en'])->assertOk()->assertJsonPath('language', 'en');
        $this->assertSame('en', $customer->fresh()->preferred_language);
    }

    public function test_admin_can_open_dashboard(): void
    {
        $admin = User::factory()->create(['role' => 'ADMIN']);
        $this->actingAs($admin)->get('/admin')->assertOk();
        $this->get('/admin/catalog')->assertOk();
    }
}
