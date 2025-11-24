document.addEventListener("DOMContentLoaded", () => {
    const usernameInput = document.getElementById("username");
    const passwordInput = document.getElementById("password");
    const actionButton = document.querySelector(".btn");
    const pageTitle = document.querySelector("h2")?.innerText.toLowerCase();
    

    if (!usernameInput || !passwordInput || !actionButton) return; // exit if elements not found

    // ---------- SIGNUP ----------
    if (pageTitle === "create account") {
        actionButton.addEventListener("click", async (e) => {
            e.preventDefault();

            const username = usernameInput.value.trim();
            const password = passwordInput.value.trim();

            if (!username || !password) {
                alert("Please enter both username and password.");
                return;
            }

            try {
                const response = await fetch("http://127.0.0.1:5000/signup", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ username, password })
                });

                const data = await response.json();
                console.log("Server response:", data);

                if (response.ok && data.user_id && data.message === "Signup successful") {
                    alert("Signup successful! Redirecting to login...");
                    window.location.href = "login.html";
                } else {
                    alert(data.message || "Signup failed. Try again.");
                }
            } catch (error) {
                console.error("Error during signup:", error);
                alert("An error occurred. Please check console and try again.");
            }
        });

    // ---------- LOGIN ----------
    } else if (pageTitle === "login") {
        actionButton.addEventListener("click", async (e) => {
            e.preventDefault();

            const username = usernameInput.value.trim();
            const password = passwordInput.value.trim();

            if (!username || !password) {
                alert("Please enter both username and password.");
                return;
            }

            try {
                const response = await fetch("http://127.0.0.1:5000/login", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ username, password })
                });

                const data = await response.json();
                console.log("Server response:", data);

                if (response.ok && data.user_id && data.message === "Login successful") {
                    alert("Login successful! Redirecting to products...");
                    localStorage.setItem("user_id", data.user_id);
                    window.location.href = "products.html";
                } else {
                    alert(data.message || "Login failed. Please try again.");
                }
            } catch (error) {
                console.error("Error during login:", error);
                alert("An error occurred. Please check console and try again.");
            }
        });
    }
});
let productsData = [];

async function loadProducts() {
    const productList = document.getElementById("product-list");
    try {
        const response = await fetch("/products");
        const products = await response.json();
        productsData = products;

        productList.innerHTML = "";

        products.forEach(product => {
            const div = document.createElement("div");
            div.className = "product-card";
            div.innerHTML = `
                <img src="${product.image_url}" alt="${product.product_name}" class="product-img">
                <h3>${product.product_name}</h3>
                <p>Price: ₹${product.price}</p>
                <button onclick="addToCart(${product.product_id})">Add to Cart</button>
            `;
            productList.appendChild(div);
        });
    } catch (err) {
        console.error("Failed to load products:", err);
        
    }
}

function addToCart(product_id) {
    const product = productsData.find(p => p.product_id === product_id);
    if (!product) return;

    let cart = JSON.parse(localStorage.getItem("cart")) || [];
    const index = cart.findIndex(p => p.product_id === product.product_id);

    if (index !== -1) {
        cart[index].quantity += 1;
    } else {
        cart.push({ ...product, quantity: 1 });
    }

    localStorage.setItem("cart", JSON.stringify(cart));
    const totalItems = cart.reduce((sum, item) => sum + item.quantity, 0);
    alert(`${totalItems} product(s) in your cart!`);
}

document.addEventListener("DOMContentLoaded", () => {
    loadProducts();

    const viewCartBtn = document.getElementById("view-cart-btn");
    if (viewCartBtn) {
        viewCartBtn.addEventListener("click", () => {
            window.location.href = "cart.html";
        });
    }
});
document.addEventListener("DOMContentLoaded", () => {
    const cartContainer = document.getElementById("cart-container");
    const totalAmountSpan = document.getElementById("total-amount");
    const checkoutBtn = document.getElementById("checkout-btn");

    // Only run if we are on the cart page
    if (!cartContainer || !totalAmountSpan || !checkoutBtn) return;

    function loadCart() {
        const cart = JSON.parse(localStorage.getItem("cart")) || [];
        cartContainer.innerHTML = "";
        let total = 0;

        if (cart.length === 0) {
            cartContainer.innerHTML = "<p>Your cart is empty.</p>";
        } else {
            cart.forEach((item, index) => {
                const div = document.createElement("div");
                div.className = "cart-item";
                div.innerHTML = `
                    <img src="${item.image_url}" alt="${item.product_name}" class="cart-img">
                    <div class="cart-details">
                        <h3>${item.product_name}</h3>
                        <p>Price: ₹${item.price}</p>
                        <div class="quantity-controls">
                            <button onclick="changeQuantity(${index}, -1)">-</button>
                            <span>${item.quantity}</span>
                            <button onclick="changeQuantity(${index}, 1)">+</button>
                        </div>
                        <p>Subtotal: ₹${item.price * item.quantity}</p>
                    </div>
                `;
                total += item.price * item.quantity;
                cartContainer.appendChild(div);
            });
        }

        totalAmountSpan.textContent = total;
    }

    // Make changeQuantity global so the buttons work
    window.changeQuantity = function(index, delta) {
        let cart = JSON.parse(localStorage.getItem("cart")) || [];
        if (!cart[index]) return;

        cart[index].quantity += delta;
        if (cart[index].quantity <= 0) {
            cart.splice(index, 1); // remove if 0
        }

        localStorage.setItem("cart", JSON.stringify(cart));
        loadCart();
    };

    // Checkout button
    checkoutBtn.addEventListener("click", () => {
        const cart = JSON.parse(localStorage.getItem("cart")) || [];
        if (cart.length === 0) {
            alert("Cart is empty!");
            return;
        }

        localStorage.removeItem("cart");
        window.location.href = "success.html";  // Redirect to success page
    });

    // Load cart when page opens
    loadCart();
});
