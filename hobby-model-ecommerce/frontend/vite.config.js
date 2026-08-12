import { defineConfig } from 'vite';
import laravel from 'laravel-vite-plugin';
import tailwindcss from '@tailwindcss/vite';

export default defineConfig({
    plugins: [
        laravel({
            input: [
                'resources/css/app.css',
                'resources/js/storefront.js',
                'resources/js/admin.js',
            ],
            refresh: [
                'resources/views/**',
                '../backend/app/**',
                '../backend/routes/**',
                '../backend/lang/**',
            ],
        }),
        tailwindcss(),
    ],
    server: {
        watch: {
            ignored: ['../backend/storage/framework/views/**'],
        },
    },
});
