function send() {

    let input = document.getElementById("msg");
    let message = input.value.trim();

    if (message === "") {
        return;
    }

    let replyBox = document.getElementById("reply");

    // User message
    replyBox.innerHTML += "<br><br><b>Hiro:</b> " + message;

    // Typing...
    replyBox.innerHTML += "<br><b>Zero Two:</b> <i>Typing...</i>";

    replyBox.scrollTop = replyBox.scrollHeight;

    fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            message: message
        })
    })
    .then(response => response.json())
    .then(data => {

        let html = replyBox.innerHTML;

        html = html.replace(
            "<b>Zero Two:</b> <i>Typing...</i>",
            "<b>Zero Two:</b> " + data.reply
        );

        replyBox.innerHTML = html;

        replyBox.scrollTop = replyBox.scrollHeight;
    })
    .catch(error => {

        replyBox.innerHTML += "<br><b>Zero Two:</b> ❌ Connection Error";

        console.error(error);
    });

    input.value = "";
}

document.getElementById("msg").addEventListener("keypress", function(event) {
    if (event.key === "Enter") {
        send();
    }
});