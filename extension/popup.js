const button = document.getElementById("summarizeBtn");
const resultDiv = document.getElementById("result");

button.addEventListener("click", async () => {

  resultDiv.innerHTML = `
  <div style="color:#38bdf8;">
    Generating AI summary...
  </div>
`;

  try {

    const [tab] = await chrome.tabs.query({
      active: true,
      currentWindow: true
    });

    const [result] = await chrome.scripting.executeScript({
      target: { tabId: tab.id },
      func: () => {
  const elements = document.querySelectorAll("p, h1, h2, h3, article");

  let text = "";

  elements.forEach(el => {
    text += el.innerText + " ";
  });

  return text;
}
    });

    const pageText = result.result;

    if (!pageText || pageText.trim().length === 0) {
      resultDiv.innerText = "No text found on page.";
      return;
    }

    const response = await fetch("http://127.0.0.1:8000/summarize", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        content: pageText
      })
    });

    const data = await response.json();

    resultDiv.innerText = data.summary;

  } catch (err) {
    console.error(err);
    resultDiv.innerText = "Error: " + err.message;
  }
});