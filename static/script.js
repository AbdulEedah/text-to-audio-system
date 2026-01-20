const form = document.getElementById("uploadForm");
const audio = document.getElementById("audio");
const container = document.getElementById("textContainer");

form.onsubmit = async (e) => {
    e.preventDefault();

    const formData = new FormData(form);
    formData.append("speed", document.getElementById("speed").value);

    const res = await fetch("/upload", {
        method: "POST",
        body: formData
    });

    const data = await res.json();
    audio.src = data.audio;

    container.innerHTML = "";

    data.pages.forEach((page, i) => {
        const div = document.createElement("div");
        div.className = "paragraph";
        div.innerText = `Page ${page.page}\n\n${page.content}`;
        container.appendChild(div);
    });
};
