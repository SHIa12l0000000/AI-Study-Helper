async function generate() {
    const text = document.getElementById("text").value;
    const mode = document.getElementById("mode").value;
    const level = document.getElementById("level").value;
    const image = document.getElementById("image").files[0];

    let formData = new FormData();
    formData.append("text", text);
    formData.append("mode", mode);
    formData.append("level", level);
    if (image) formData.append("image", image);

    document.getElementById("output").innerText = "Generating...";

    const response = await fetch("/generate", {
        method: "POST",
        body: formData
    });

    const data = await response.json();
    document.getElementById("output").innerText = data.result;
}
