function checkQuiz() {
    const answers = document.querySelectorAll('#quiz-form input:checked');
    const result = document.getElementById('result');

    let score = 0;

    answers.forEach(answer => {
        score += Number(answer.value);
    });

    result.textContent = `Правильных ответов: ${score} из 3`;
    result.style.color = score === 3 ? 'lightgreen' : 'tomato';
}