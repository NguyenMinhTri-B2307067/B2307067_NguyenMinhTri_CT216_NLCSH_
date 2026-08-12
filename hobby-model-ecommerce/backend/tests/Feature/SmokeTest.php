<?php

namespace Tests\Feature;

use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

class SmokeTest extends TestCase
{
    use RefreshDatabase;

    public function test_home_page_renders_with_an_empty_catalog(): void
    {
        $this->get('/')->assertOk()->assertSee('ELITE PC');
    }
}
