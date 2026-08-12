document.addEventListener("DOMContentLoaded", function () {

    // ======================================================
    // AUTO HIDE FLASH MESSAGES
    // ======================================================

    const alerts = document.querySelectorAll(".alert");

    alerts.forEach(function (alert) {

        setTimeout(function () {

            alert.style.opacity = "0";

            setTimeout(function () {
                alert.remove();
            }, 500);

        }, 4000);

    });


    // ======================================================
    // PASSWORD CONFIRMATION
    // ======================================================

    const password = document.getElementById("password");
    const confirmPassword =
        document.getElementById("confirm_password");

    if (password && confirmPassword) {

        confirmPassword.addEventListener(
            "input",
            function () {

                if (
                    confirmPassword.value &&
                    password.value !== confirmPassword.value
                ) {

                    confirmPassword.style.borderColor =
                        "#ef4444";

                } else {

                    confirmPassword.style.borderColor =
                        "#475569";

                }

            }
        );

    }

});