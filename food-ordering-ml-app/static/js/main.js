// Complete FoodieHub JS - All Features + Dropdown/Filter + Infinite Scroll

// Cart persistence
let cart = JSON.parse(localStorage.getItem('foodieCart')) || [];

// Global update cart count
function updateCartCount() {
    const counts = document.querySelectorAll('#cart-count, #cart-count-nav');
    const totalItems = cart.reduce((sum, item) => sum + item.qty, 0);
    counts.forEach(count => count.textContent = totalItems);
}

// Add to cart
function addToCart(name, price, image = null) {
    const existing = cart.find(item => item.name === name);
    if (existing) {
        existing.qty += 1;
    } else {
        cart.push({name, price, qty: 1, image});
    }
    localStorage.setItem('foodieCart', JSON.stringify(cart));
    updateCartCount();
    showToast(`Added ${name.slice(0,25)}! 🛒 (₹${Math.round(price)})`);
}

// Toast notification
function showToast(message) {
    let toast = document.getElementById('cart-toast');
    if (!toast) {
        toast = document.createElement('div');
        toast.id = 'cart-toast';
        toast.className = 'fixed bottom-6 right-6 bg-emerald-500 text-white p-6 rounded-2xl shadow-2xl z-50 hidden';
        document.body.appendChild(toast);
    }
    toast.textContent = message;
    toast.classList.remove('hidden');
    toast.style.animation = 'slideInRight 0.4s ease';
    setTimeout(() => toast.classList.add('hidden'), 3000);
}

// Debounce
function debounce(func, wait) {
    let timeout;
    return (...args) => {
        clearTimeout(timeout);
        timeout = setTimeout(() => func(...args), wait);
    };
}

// Category filter + search
async function filterFoods() {
    const search = document.getElementById('search')?.value.toLowerCase() || '';
    const category = document.getElementById('category-filter')?.value || '';
    
    const params = new URLSearchParams();
    if (category) params.append('category', category);
    
    const response = await fetch(`/api/foods?${params}`);
    const data = await response.json();
    
    console.log('Filter results:', data.foods.length, 'items for category:', category);
    renderFoods(data.foods);
}

// Load/render foods (infinite scroll ready)
async function loadFoods(page = 1, append = false) {
    const params = new URLSearchParams({page: page.toString()});
    const category = document.getElementById('category-filter')?.value;
    if (category) params.append('category', category);
    
    const response = await fetch(`/api/foods?${params}`);
    const data = await response.json();
    
    renderFoods(data.foods, append);
}

// Render food grid
function renderFoods(foods, append = false) {
    const grid = document.getElementById('food-grid');
    if (!append) grid.innerHTML = '';
    
    foods.forEach(food => {
        const card = createFoodCard(food);
        grid.appendChild(card);
    });
}

// Create individual food card
function createFoodCard(food) {
    const div = document.createElement('div');
    div.className = 'group bg-white/90 backdrop-blur-xl rounded-3xl p-6 shadow-xl hover:shadow-2xl hover:scale-105 cursor-pointer border border-orange-100 hover:border-orange-300 mb-6';
    div.innerHTML = `
        <img src="${food.image}" alt="${food.food_name}" class="w-full h-48 object-cover rounded-2xl mb-4 shadow-md">
        <h3 class="font-bold text-xl mb-2 line-clamp-2">${food.food_name}</h3>
        <div class="flex items-center justify-between mb-4">
            <span class="text-2xl">⭐${food.rating.toFixed(1)}</span>
            <span class="text-sm text-gray-500">${food.category}</span>
        </div>
        <div class="text-2xl font-bold text-orange-500 mb-4">₹${Math.round(food.price)}</div>
        <div class="flex gap-3">
            <button onclick="showRecs(${food.food_id})" class="flex-1 bg-gradient-to-r from-orange-500 to-red-500 text-white py-3 px-4 rounded-xl font-semibold hover:from-orange-600">
                🤖 Recs
            </button>
            <button onclick="addToCart('${food.food_name.replace(/'/g, "\\'")}', ${food.price}, '${food.image}')" class="bg-emerald-500 text-white py-3 px-4 rounded-xl hover:bg-emerald-600">
                🛒 Add
            </button>
        </div>
    `;
    return div;
}

// Rec modal
async function showRecs(foodId) {
    const modal = document.getElementById('rec-modal');
    const grid = document.getElementById('recs-grid');
    
    const data = await fetch(`/api/recommend/${foodId}`).then(r => r.json());
    grid.innerHTML = '';
    
    data.recommendations.forEach((rec, i) => {
        const card = document.createElement('div');
        card.className = 'p-6 bg-orange-50 rounded-2xl hover:shadow-xl';
        card.innerHTML = `
            <img src="${rec.image}" class="w-full h-32 object-cover rounded-xl mb-3">
            <h4 class="font-bold">${rec.food_name}</h4>
            <div>Similarity: ${Math.round(data.similarity[i]*100)}%</div>
            <div class="flex justify-between mt-2">
                ⭐${rec.rating.toFixed(1)} | ₹${Math.round(rec.price)}
            </div>
        `;
        grid.appendChild(card);
    });
    
    modal.classList.remove('hidden');
}

// Close modal
function closeModal() {
    document.getElementById('rec-modal')?.classList.add('hidden');
    document.getElementById('sentiment-modal')?.classList.add('hidden');
}

// Infinite scroll
let currentPage = 1;
window.addEventListener('scroll', () => {
    if (window.innerHeight + window.scrollY >= document.body.offsetHeight - 1000) {
        currentPage++;
        loadFoods(currentPage, true);
    }
});

// Init
document.addEventListener('DOMContentLoaded', () => {
    updateCartCount();
    loadFoods(1);
    
    // Events
    const search = document.getElementById('search');
    const filter = document.getElementById('category-filter');
    if (search) search.addEventListener('input', debounce(filterFoods, 300));
    if (filter) filter.addEventListener('change', filterFoods);
    
    // Cart links
    document.querySelectorAll('a[href="/cart"]').forEach(link => {
        link.href = '/cart';
    });
    
    console.log('FoodieHub FULLY loaded - 40+ foods, cart, mood ready! 🌟');
});

