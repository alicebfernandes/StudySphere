document.addEventListener("DOMContentLoaded", function () {

    const allCards = JSON.parse(
        document.getElementById("flashcardData").textContent
    );

    let activeCards = [...allCards];
    let currentIndex = 0;
    let showingAnswer = false;
    let ratings = {};

    const courseFilter = document.getElementById("courseFilter");
    const studyCard = document.getElementById("studyCard");
    const cardText = document.getElementById("cardText");
    const cardSide = document.getElementById("cardSide");
    const cardCourse = document.getElementById("cardCourse");
    const cardCounter = document.getElementById("cardCounter");

    const previousBtn = document.getElementById("previousBtn");
    const nextBtn = document.getElementById("nextBtn");
    const knownBtn = document.getElementById("knownBtn");
    const reviewBtn = document.getElementById("reviewBtn");
    const shuffleBtn = document.getElementById("shuffleBtn");
    const restartBtn = document.getElementById("restartBtn");

    function displayCard() {

        const card = activeCards[currentIndex];

        cardCourse.textContent = card.course;

        cardCounter.textContent =
            `Card ${currentIndex + 1} of ${activeCards.length}`;

        cardSide.textContent =
            showingAnswer ? "ANSWER" : "QUESTION";

        cardText.textContent =
            showingAnswer ? card.answer : card.question;

        studyCard.classList.toggle(
            "showing-answer",
            showingAnswer
        );

        previousBtn.disabled = currentIndex === 0;

        nextBtn.disabled =
            currentIndex === activeCards.length - 1;

        knownBtn.disabled = !showingAnswer;
        reviewBtn.disabled = !showingAnswer;

        updateStatistics();
    }

    function updateStatistics() {

        const activeRatings = activeCards
            .map(card => ratings[card.id])
            .filter(rating => rating !== undefined);

        const known = activeRatings.filter(
            rating => rating === "known"
        ).length;

        const review = activeRatings.filter(
            rating => rating === "review"
        ).length;

        const studied = known + review;

        document.getElementById("studiedCount").textContent =
            `${studied}/${activeCards.length}`;

        document.getElementById("knownCount").textContent =
            known;

        document.getElementById("reviewCount").textContent =
            review;

        const percentage =
            (studied / activeCards.length) * 100;

        document.getElementById("studyProgress").style.width =
            `${percentage}%`;

        const message = document.getElementById("sessionMessage");

        if (studied === activeCards.length) {

            if (review === 0) {
                message.textContent =
                    "Great work! You marked every card as known.";
            } else {
                message.textContent =
                    `Session complete! Review ${review} difficult card(s) again.`;
            }

        } else {
            message.textContent = "";
        }
    }

    function changeCard(index) {

        currentIndex = index;
        showingAnswer = false;

        displayCard();
    }

    function rateCard(rating) {

        if (!showingAnswer) {
            return;
        }

        const card = activeCards[currentIndex];

        ratings[card.id] = rating;

        // Move to the next unreviewed card.
        for (let offset = 1; offset < activeCards.length; offset++) {

            const nextIndex =
                (currentIndex + offset) % activeCards.length;

            if (ratings[activeCards[nextIndex].id] === undefined) {

                changeCard(nextIndex);
                return;
            }
        }

        updateStatistics();
    }

    studyCard.addEventListener("click", function () {

        showingAnswer = !showingAnswer;

        displayCard();
    });

    previousBtn.addEventListener("click", function () {

        if (currentIndex > 0) {
            changeCard(currentIndex - 1);
        }
    });

    nextBtn.addEventListener("click", function () {

        if (currentIndex < activeCards.length - 1) {
            changeCard(currentIndex + 1);
        }
    });

    knownBtn.addEventListener("click", function () {

        rateCard("known");
    });

    reviewBtn.addEventListener("click", function () {

        rateCard("review");
    });

    courseFilter.addEventListener("change", function () {

        const selectedCourse = courseFilter.value;

        activeCards = allCards.filter(card =>
            selectedCourse === "" ||
            card.course === selectedCourse
        );

        changeCard(0);
    });

    shuffleBtn.addEventListener("click", function () {

        for (let i = activeCards.length - 1; i > 0; i--) {

            const j = Math.floor(Math.random() * (i + 1));

            [activeCards[i], activeCards[j]] =
                [activeCards[j], activeCards[i]];
        }

        changeCard(0);
    });

    restartBtn.addEventListener("click", function () {

        ratings = {};

        changeCard(0);
    });

    displayCard();

});