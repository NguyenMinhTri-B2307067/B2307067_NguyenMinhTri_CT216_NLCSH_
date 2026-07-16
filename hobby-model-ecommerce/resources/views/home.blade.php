@extends('layouts.app')

@section('content')
<style>
    .hero-section {
        background: radial-gradient(circle at right, #1a2a36 0%, #0B1117 60%);
        padding: 80px 0;
    }
    .category-pill {
        background-color: transparent; border: 1px solid #374151; color: #9CA3AF;
        border-radius: 20px; padding: 6px 20px; text-decoration: none; transition: 0.3s;
    }
    .category-pill:hover, .category-pill.active {
        border-color: #66E8E8; color: #66E8E8;
    }
    .product-card {
        background: linear-gradient(180deg, #141C25 0%, #0B1117 100%);
        border: 1px solid #1F2937; border-radius: 12px; overflow: hidden; transition: 0.3s;
    }
    .product-card:hover { transform: translateY(-5px); border-color: #374151; }
    .badge-crm {
        background-color: rgba(102, 232, 232, 0.1); border: 1px solid #66E8E8;
        color: #66E8E8; font-size: 0.75rem; padding: 4px 8px; border-radius: 4px;
    }
    .btn-cart-sm {
        background-color: rgba(255,255,255,0.1); color: #fff;
        border: none; border-radius: 8px; width: 35px; height: 35px;
    }
    .btn-cart-sm:hover { background-color: #66E8E8; color: #000; }
</style>

<div class="hero-section">
    <div class="container">
        <div class="row align-items-center">
            <div class="col-lg-6">
                <h1 class="display-4 fw-bold mb-3">
                    Expand Your <br> <span class="text-cyan">Collection.</span>
                </h1>
                <p class="text-secondary mb-4" style="font-size: 1.1rem; max-width: 450px;">
                    Discover exclusive, limited-edition figures and statues. Curated for the elite collector who demands perfection in every detail.
                </p>
                <div class="d-flex gap-3 mb-5">
                    <button class="btn bg-cyan btn-glow fw-bold px-4 rounded-pill">Shop New Arrivals &rarr;</button>
                    <button class="btn btn-outline-light rounded-pill px-4"><i class="bi bi-play-circle me-2"></i> Watch Trailer</button>
                </div>
                
                <div class="d-flex gap-5 mt-4">
                    <div>
                        <h2 class="fw-bold mb-0 text-white">500+</h2>
                        <small class="text-secondary fw-bold" style="letter-spacing: 1px; font-size: 0.7rem;">PREMIUM FIGURES</small>
                    </div>
                    <div>
                        <h2 class="fw-bold mb-0 text-cyan">24h</h2>
                        <small class="text-secondary fw-bold" style="letter-spacing: 1px; font-size: 0.7rem;">EARLY ACCESS</small>
                    </div>
                    <div>
                        <h2 class="fw-bold mb-0 text-white">10k</h2>
                        <small class="text-secondary fw-bold" style="letter-spacing: 1px; font-size: 0.7rem;">ELITE MEMBERS</small>
                    </div>
                </div>
            </div>
            <div class="col-lg-6 d-none d-lg-block text-center">
                <img src="https://via.placeholder.com/400x500/141C25/66E8E8?text=Mecha+Display+Case" alt="Display" class="img-fluid rounded" style="opacity: 0.8; box-shadow: 0 0 40px rgba(102, 232, 232, 0.1);">
            </div>
        </div>
    </div>
</div>

<div class="container pb-5">
    <div class="d-flex gap-3 mb-5 overflow-auto pb-2" style="white-space: nowrap;">
        <a href="#" class="category-pill active">All Collections</a>
        <a href="#" class="category-pill">Marvel</a>
        <a href="#" class="category-pill">DC Comics</a>
        <a href="#" class="category-pill">Anime</a>
        <a href="#" class="category-pill">1/6 Scale</a>
        <a href="#" class="category-pill">Mecha</a>
        <a href="#" class="category-pill">Statues</a>
    </div>

    <div class="d-flex justify-content-between align-items-center mb-4">
        <h3 class="fw-bold mb-0">Recommended For You</h3>
        <a href="#" class="text-cyan text-decoration-none" style="font-size: 0.9rem;">View All &rsaquo;</a>
    </div>

    <div class="row g-4">
        <div class="col-12 col-md-6 col-lg-3">
            <div class="product-card h-100 p-3 relative">
                <div class="position-absolute top-0 start-0 p-3 z-3">
                    <span class="badge bg-dark border border-secondary mb-1">CYBER SERIES</span><br>
                    <span class="badge-crm"><i class="bi bi-database me-1"></i>+150 Pts</span>
                </div>
                <img src="https://via.placeholder.com/300x350/222/66E8E8?text=Shadow+Strider" class="img-fluid rounded mb-3 w-100" style="object-fit: cover; height: 250px;">
                <div class="d-flex justify-content-between align-items-end">
                    <div>
                        <h6 class="text-white fw-bold mb-1">Shadow Strider M...</h6>
                        <span class="text-secondary">$299.99</span>
                    </div>
                    <button class="btn-cart-sm"><i class="bi bi-cart-plus"></i></button>
                </div>
            </div>
        </div>

        <div class="col-12 col-md-6 col-lg-3">
            <div class="product-card h-100 p-3 relative">
                <div class="position-absolute top-0 start-0 p-3 z-3">
                    <span class="badge bg-dark border border-secondary mb-1">MECHA CORE</span><br>
                    <span class="badge-crm"><i class="bi bi-database me-1"></i>+450 Pts</span>
                </div>
                <img src="https://via.placeholder.com/300x350/222/66E8E8?text=Aegis+Titan" class="img-fluid rounded mb-3 w-100" style="object-fit: cover; height: 250px;">
                <div class="d-flex justify-content-between align-items-end">
                    <div>
                        <h6 class="text-white fw-bold mb-1">Aegis Titan Premium</h6>
                        <span class="text-secondary">$899.99</span>
                    </div>
                    <button class="btn-cart-sm"><i class="bi bi-cart-plus"></i></button>
                </div>
            </div>
        </div>

        <div class="col-12 col-md-6 col-lg-3">
            <div class="product-card h-100 p-3 relative">
                <div class="position-absolute top-0 start-0 p-3 z-3">
                    <span class="badge bg-dark border border-secondary mb-1">FANTASY REALM</span><br>
                    <span class="badge-crm"><i class="bi bi-database me-1"></i>+120 Pts</span>
                </div>
                <img src="https://via.placeholder.com/300x350/222/66E8E8?text=Valkyrie" class="img-fluid rounded mb-3 w-100" style="object-fit: cover; height: 250px;">
                <div class="d-flex justify-content-between align-items-end">
                    <div>
                        <h6 class="text-white fw-bold mb-1">Valkyrie Comman...</h6>
                        <span class="text-secondary">$249.99</span>
                    </div>
                    <button class="btn-cart-sm"><i class="bi bi-cart-plus"></i></button>
                </div>
            </div>
        </div>

        <div class="col-12 col-md-6 col-lg-3">
            <div class="product-card h-100 p-3 relative">
                <div class="position-absolute top-0 start-0 p-3 z-3">
                    <span class="badge bg-dark border border-secondary mb-1">ANIME LEGENDS</span><br>
                    <span class="badge-crm"><i class="bi bi-database me-1"></i>+200 Pts</span>
                </div>
                <img src="https://via.placeholder.com/300x350/222/66E8E8?text=Impact+Hero" class="img-fluid rounded mb-3 w-100" style="object-fit: cover; height: 250px;">
                <div class="d-flex justify-content-between align-items-end">
                    <div>
                        <h6 class="text-white fw-bold mb-1">Impact Hero 1/7</h6>
                        <span class="text-secondary">$189.99</span>
                    </div>
                    <button class="btn-cart-sm"><i class="bi bi-cart-plus"></i></button>
                </div>
            </div>
        </div>
    </div>
</div>
@endsection