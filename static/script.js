const darkBtn = document.querySelector(".btn-dark");

if (darkBtn) {

    darkBtn.addEventListener("click", () => {

        document.body.classList.toggle("bg-dark");
        document.body.classList.toggle("text-white");

        document.querySelectorAll(".card").forEach(card => {
            card.classList.toggle("bg-dark");
            card.classList.toggle("text-white");
        });

    });

}

let time = 25 * 60;
let timer;
let running = false;

const timerDisplay = document.getElementById("timer");

function updateTimer(){

    if(!timerDisplay) return;

    const minutes = Math.floor(time / 60);
    const seconds = time % 60;

    timerDisplay.innerHTML =
        `${String(minutes).padStart(2,'0')}:${String(seconds).padStart(2,'0')}`;

}

updateTimer();

const startBtn = document.querySelector(".btn-success");
const resetBtn = document.querySelector(".btn-danger");

if(startBtn && timerDisplay){

    startBtn.addEventListener("click",()=>{

        if(running) return;

        running = true;

        timer = setInterval(()=>{

            if(time > 0){

                time--;

                updateTimer();

            }

            else{

                clearInterval(timer);

                alert("🎉 Pomodoro Complete!");

                running = false;

            }

        },1000);

    });

}

if(resetBtn && timerDisplay){

    resetBtn.addEventListener("click",()=>{

        clearInterval(timer);

        time = 25*60;

        running = false;

        updateTimer();

    });

}

const search = document.getElementById("searchTask");

if(search){

search.addEventListener("keyup",function(){

let filter = search.value.toLowerCase();

let rows = document.querySelectorAll("#taskTable tr");

rows.forEach(row=>{

let text = row.innerText.toLowerCase();

row.style.display =
text.includes(filter) ? "" : "none";

});

});

}

const cards = document.querySelectorAll(".card");

cards.forEach((card,index)=>{

card.style.opacity="0";

card.style.transform="translateY(30px)";

setTimeout(()=>{

card.style.transition=".5s";

card.style.opacity="1";

card.style.transform="translateY(0)";

},index*100);

});


document.querySelectorAll(".display-5").forEach(counter=>{

const target =
parseInt(counter.innerText);

if(isNaN(target)) return;

let count=0;

const speed=20;

const update=()=>{

count+=Math.ceil(target/40);

if(count>=target){

counter.innerText=target;

}

else{

counter.innerText=count;

setTimeout(update,speed);

}

};

update();

});

document.querySelectorAll('a[href^="#"]').forEach(anchor=>{

anchor.addEventListener("click",function(e){

e.preventDefault();

document.querySelector(this.getAttribute("href"))
.scrollIntoView({

behavior:"smooth"

});

});

});

window.addEventListener("load",()=>{

console.log("📚 Welcome to StudyVerse!");

});

const today = new Date();

console.log(today.toDateString());

document.addEventListener("keydown",(e)=>{

if(e.ctrlKey && e.key==="/"){

alert("📚 StudyVerse Shortcut Activated!");

}

});