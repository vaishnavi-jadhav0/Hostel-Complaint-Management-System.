// 🌷 HostelBloom JavaScript

document.addEventListener("DOMContentLoaded", function () {

    // Smooth page appearance
    document.body.classList.add("loaded");


    // Add confirmation before submitting a complaint
    const complaintForm = document.querySelector(
        'form[action="/complaint"], .complaint-card form'
    );

    if (complaintForm) {

        complaintForm.addEventListener("submit", function (event) {

            const category =
                document.querySelector("#category") ||
                document.querySelector('select[name="category"]');

            const description =
                document.querySelector("#description") ||
                document.querySelector('textarea[name="description"]');

            if (!category || !description) {
                return;
            }

            if (
                category.value === "" ||
                description.value.trim() === ""
            ) {
                event.preventDefault();

                alert("Please fill in all the details 🌷");

                return;
            }

            const confirmSubmit = confirm(
                "Are you sure you want to submit this complaint? ♡"
            );

            if (!confirmSubmit) {
                event.preventDefault();
            }
        });
    }


    // Character counter for complaint description
    const textarea =
        document.querySelector("#description") ||
        document.querySelector('textarea[name="description"]');

    if (textarea) {

        const counter = document.createElement("small");

        counter.className = "character-count";

        textarea.parentNode.appendChild(counter);


        function updateCounter() {

            const length = textarea.value.length;

            counter.textContent =
                length + " characters";

        }


        textarea.addEventListener(
            "input",
            updateCounter
        );

        updateCounter();
    }


    // Automatically hide flash messages
    const messages =
        document.querySelector(".message-box");

    if (messages) {

        setTimeout(function () {

            messages.style.opacity = "0";

            messages.style.transform =
                "translateY(-10px)";

            setTimeout(function () {

                messages.remove();

            }, 500);

        }, 3500);
    }


    // Add a small animation to complaint cards
    const cards =
        document.querySelectorAll(
            ".complaint-item, .admin-card, .feature-card"
        );

    cards.forEach(function (card, index) {

        card.style.animationDelay =
            (index * 0.08) + "s";

        card.classList.add("fade-in");

    });


    // Mobile menu-style feedback
    const navLinks =
        document.querySelectorAll(".nav-links a");

    navLinks.forEach(function (link) {

        link.addEventListener("click", function () {

            link.style.opacity = "0.6";

        });

    });

});