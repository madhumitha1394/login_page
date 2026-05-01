function login() {
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;

    fetch("http://127.0.0.1:8000/api/login/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ username, password })
    })
    .then(res => res.json())
    .then(data => {
        if (data.msg === "Login success") {
            document.getElementById("message").innerText = "Login successful ✅";
        } else {
            document.getElementById("message").innerText = "Invalid login ❌";
        }
    });
}