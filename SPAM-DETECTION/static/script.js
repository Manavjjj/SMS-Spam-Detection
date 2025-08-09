function checkSpam() {
  var inputText = document.getElementById('inputText').value;

  if (inputText.trim() === "") {
    alert("Please enter some text.");
    return;
  }

  fetch('/check_spam', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ text: inputText })
  })
  .then(response => response.json())
  .then(data => {
    document.getElementById('result').innerText = `Prediction: ${data.prediction}`;
  })
  .catch(error => {
    console.error('Error:', error);
  });
}
  