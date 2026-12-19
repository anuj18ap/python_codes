const kuldip = document.getElementById("Kuldip")
let a =0
const clickk = ()=>{
    console.log(a++);
    
   if(kuldip.style.color == "red"){
    kuldip.style.color = 'black'
   }
   else{
    kuldip.style.color ="red"
   }
}
kuldip.addEventListener('click',clickk)

console.log(kuldip);

