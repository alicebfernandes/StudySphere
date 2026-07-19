document.addEventListener("DOMContentLoaded", function () {

    const form = document.getElementById("aiAssistantForm");
    const notes = document.getElementById("notes");
    const characterCount = document.getElementById("characterCount");
    const generateBtn = document.getElementById("generateBtn");
    const loading = document.getElementById("aiLoading");

    const copyBtn = document.getElementById("copyBtn");
    const downloadBtn = document.getElementById("downloadBtn");
    const responseText = document.getElementById("responseText");

    // Update the character counter
    function updateCharacterCount() {

        characterCount.textContent = notes.value.length;

    }

    notes.addEventListener("input", updateCharacterCount);

    updateCharacterCount();

    // Show loading state during AI generation
    form.addEventListener("submit", function () {

        generateBtn.disabled = true;

        generateBtn.textContent = "Generating Response...";

        loading.classList.remove("d-none");

    });

    // Copy the generated response
    if (copyBtn && responseText) {

        copyBtn.addEventListener("click", async function () {

            try {

                await navigator.clipboard.writeText(
                    responseText.textContent
                );

                copyBtn.textContent = "Copied!";

                setTimeout(function () {

                    copyBtn.textContent = "Copy";

                }, 2000);

            } catch (error) {

                alert(
                    "Could not copy automatically. " +
                    "Please select and copy the text manually."
                );

            }

        });

    }

    // Download the response as a text file
    if (downloadBtn && responseText) {

        downloadBtn.addEventListener("click", function () {

            const content = responseText.textContent;

            const file = new Blob(
                [content],
                { type: "text/plain;charset=utf-8" }
            );

            const url = URL.createObjectURL(file);

            const link = document.createElement("a");

            link.href = url;

            link.download = "StudySphere_AI_Study_Material.txt";

            document.body.appendChild(link);

            link.click();

            link.remove();

            setTimeout(function () {

                URL.revokeObjectURL(url);

            }, 1000);

        });

    }

    // Scroll to the generated response
    const response = document.getElementById("aiResponse");

    if (response) {

        response.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

    }

});