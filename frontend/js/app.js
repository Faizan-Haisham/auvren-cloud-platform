
let cart = JSON.parse(localStorage.getItem("cart") || "{}");

function renderProducts(category, containerId) {
    document.getElementById(containerId).innerHTML = products
        .filter(p => p.category === category)
        .map(p => `
            <article class="product-card">
                ${p.image
                    ? `<img src="assets/images/${p.image}" alt="${p.name}">`
                    : `<div class="image-placeholder">Photography Services</div>`
                }
                <div class="product-info">
                    <h3>${p.name}</h3>
                    <p>${p.description}</p>
                    <strong>PKR ${p.price.toLocaleString()}</strong>
                    <button class="btn" onclick="addToCart(${p.id})">
                        ${p.category === "service" ? "Book Session" : "Add to Cart"}
                    </button>
                </div>
            </article>
        `).join("");
}

function addToCart(id) {
    cart[id] = (cart[id] || 0) + 1;
    updateCart();
}

function changeQuantity(id, amount) {
    cart[id] = (cart[id] || 0) + amount;
    if (cart[id] <= 0) delete cart[id];
    updateCart();
}

function removeItem(id) {
    delete cart[id];
    updateCart();
}

function updateCart() {
    localStorage.setItem("cart", JSON.stringify(cart));

    let total = 0;
    let count = 0;

    document.getElementById("cart-items").innerHTML =
        Object.entries(cart).map(([id, quantity]) => {
            const p = products.find(p => p.id === Number(id));
            if (!p) return "";

            total += p.price * quantity;
            count += quantity;

            return `
                <div class="cart-item">
                    <strong>${p.name}</strong>
                    <span>PKR ${(p.price * quantity).toLocaleString()}</span>
                    <div class="cart-controls">
                        <button onclick="changeQuantity(${id}, -1)">−</button>
                        <span>${quantity}</span>
                        <button onclick="changeQuantity(${id}, 1)">+</button>
                        <button onclick="removeItem(${id})">Remove</button>
                    </div>
                </div>
            `;
        }).join("") || "<p>Your cart is empty.</p>";

    document.getElementById("cart-count").textContent = count;
    document.getElementById("cart-total").textContent =
        "PKR " + total.toLocaleString();
}

renderProducts("service", "service-list");
renderProducts("print", "print-list");
updateCart();

document.getElementById("checkout-form")
    .addEventListener("submit", async (event) => {

        event.preventDefault();

        const message = document.getElementById("order-message");

        if (Object.keys(cart).length === 0) {
            message.textContent = "Your cart is empty.";
            return;
        }

        const order = {
            name: document.getElementById("customer-name").value,
            email: document.getElementById("customer-email").value,
            items: Object.entries(cart).map(([id, quantity]) => ({
                product_id: Number(id),
                quantity: quantity
            }))
        };

        try {
            const response = await fetch("/api/orders", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify(order)
            });

            if (!response.ok) {
                throw new Error("Order failed");
            }

            const result = await response.json();

            message.textContent =
                "Order submitted successfully! ID: " + result.order_id;

            cart = {};
            updateCart();
            event.target.reset();

        } catch (error) {
            message.textContent = "Unable to place order. Try again.";
        }
    });