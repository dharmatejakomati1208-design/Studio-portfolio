document.addEventListener("DOMContentLoaded", () => {
    // 1. Double-booking check in Booking form
    const dateInput = document.getElementById("event_date");
    if (dateInput) {
        // Set minimum booking date to today
        const today = new Date().toISOString().split("T")[0];
        dateInput.min = today;
        
        dateInput.addEventListener("change", () => {
            const selectedDate = dateInput.value;
            if (!selectedDate) return;
            
            // Fetch booked slots for this date
            fetch(`/api/booked-slots?date=${selectedDate}`)
                .then(response => response.json())
                .then(bookedSlots => {
                    const slotRadios = document.querySelectorAll("input[name='time_slot']");
                    
                    slotRadios.forEach(radio => {
                        const label = radio.nextElementSibling;
                        if (bookedSlots.includes(radio.value)) {
                            radio.disabled = true;
                            radio.checked = false;
                            if (label) {
                                label.title = "This slot is already booked";
                            }
                        } else {
                            radio.disabled = false;
                            if (label) {
                                label.removeAttribute("title");
                            }
                        }
                    });
                })
                .catch(error => {
                    console.error("Error fetching booked slots:", error);
                });
        });
    }

    // 2. Client-side Register Passwords match validation
    const registerForm = document.getElementById("registerForm");
    if (registerForm) {
        registerForm.addEventListener("submit", (e) => {
            const password = document.getElementById("password").value;
            const confirmPassword = document.getElementById("confirm_password").value;
            
            if (password !== confirmPassword) {
                e.preventDefault();
                alert("Passwords do not match!");
            }
        });
    }

    // 3. Admin services edit modal population helper
    const editServiceButtons = document.querySelectorAll(".edit-service-btn");
    if (editServiceButtons.length > 0) {
        editServiceButtons.forEach(button => {
            button.addEventListener("click", () => {
                const id = button.getAttribute("data-id");
                const name = button.getAttribute("data-name");
                const desc = button.getAttribute("data-desc");
                const price = button.getAttribute("data-price");
                
                // Populate edit modal fields
                document.getElementById("edit_service_id").value = id;
                document.getElementById("edit_service_name").value = name;
                document.getElementById("edit_description").value = desc;
                document.getElementById("edit_price").value = price;
            });
        });
    }
});
