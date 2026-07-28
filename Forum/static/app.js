function showNotification() {

    function showCommentNotification(username) {
    const notifBox = document.getElementById("notifBox");

    notifBox.innerHTML = "🔔 New comment from: " + username;







function addComment() {
    const username = document.getElementById("username").value;

    showCommentNotification(username);
}

}

}
