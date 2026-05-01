const registerForm = document.getElementById("registerForm");

if (registerForm) {
    registerForm.addEventListener("submit", function (e) {
        e.preventDefault();

        let name = document.getElementById("name").value;
        let email = document.getElementById("email").value;
        let password = document.getElementById("password").value;
        let confirmPassword = document.getElementById("confirmPassword").value;
        let msg = document.getElementById("registerMsg");

        if (password !== confirmPassword) {
            msg.style.color = "red";
            msg.innerText = "Passwords do not match!";
            return;
        }

        let user = {
            name: name,
            email: email,
            password: password
        };

        localStorage.setItem(email, JSON.stringify(user));

        msg.style.color = "green";
        msg.innerText = "Registration successful!";
    });
}

const loginForm = document.getElementById("loginForm");

if (loginForm) {
    loginForm.addEventListener("submit", function (e) {
        e.preventDefault();

        let email = document.getElementById("loginEmail").value;
        let password = document.getElementById("loginPassword").value;
        let msg = document.getElementById("loginMsg");

        let userData = localStorage.getItem(email);

        if (!userData) {
            msg.style.color = "red";
            msg.innerText = "User not found!";
            return;
        }

        let user = JSON.parse(userData);

        if (user.password === password) {
            msg.style.color = "green";
            msg.innerText = "Login successful!";
        } else {
            msg.style.color = "red";
            msg.innerText = "Incorrect password!";
        }
    });
}

