let cars= document.getElementById("cars");
let number= document.getElementById("number");

function carsreq(){
    if (number.value>0){
    cars.textContent=" No Of Cars Required are: "+Math.ceil(number.value/5);
    cars.style.color="orange";
    } 
    else {
        cars.textContent="Error: Minimum number is 1";
        number.value=0;
        cars.style.color="red";
    }
}




































// let count=document.getElementById("count")
// let result=document.getElementById('result')


// function btn(){
//     val=count.value
//     result.textcontent=(Math.ceil(val/5),"cars required");
// }