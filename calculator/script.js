let lastOpperation;
const arithmeticOperators = ["÷", "×", "−", "+", "(", ")"];

$(document).ready(function(){

  $("button").click(function(){
        scrollRight();    
  });
  $("#lastExpresion").click(function(){
            
        document.getElementById("result").value = this.value;
        lastOpperation = undefined;
        this.value = "";
  });
  
});

//EVENT LISTENERS//

document.addEventListener("keyup", function(event) {    

    switch(event.key){
        case "1":
        case "2":
        case "3":
        case "4":
        case "5":
        case "6":
        case "7":
        case "8":
        case "9":
        case "0":
            onNumber(event.key);
            break;
        case "-":
            onArithmeticOperator("−");
            break;
        case "+":
            onArithmeticOperator("+");
            break;
        case "*":
            onArithmeticOperator("×");
            break;
        case "/":
            onArithmeticOperator("÷");            
            break;
        case("("):
        case(")"):
            onBracket(event.key);
            break;
        case(","):
            onDecimalSeparator();
        case("Backspace"):
            doDel();
            break;
        case("Enter"):
            evaluateExpresion();
            break;
        case("Escape"):
            clearAll();
            break
        default:
            console.log(event.key);
            return;
            break;

    }

    scrollRight();
});

//EVALUATE FUNCTIONS//


function evaluateExpresion(){
    
    let input = $("#result").val();
    let result = 0;
    let isContainDigits = /([0-9])/.test(input);
    let isOnlyDigits = !/(×−|÷−|[÷×−+\(\)])/g.test(input);
    
    console.log(lastOpperation);
    if(isOnlyDigits && lastOpperation != undefined){
        let newInput = "";
        for (let i = 0; i < lastOpperation.length; i++) {
            if(isContain([lastOpperation[i], arithmeticOperators]) ){
                newInput = "";
            }
            newInput += lastOpperation[i];
        }
        input+=newInput;
    }

    if(isContainDigits && input != "0"){

        try{
            result = calculateResult(input.replaceAll(",", "."));
            document.getElementById("lastExpresion").value = input.replaceAll(".", ",");
        }catch{
            result = "Undefined";
        }

    }


    document.getElementById("result").value = result;
}


function calculateResult(input){
    input = doInBracketOpperations(input);

    let numbers = input.match(/(\d+\.\d+|\d+,\d+)|\d+/g);

    let opperators = input.match(/(×−|÷−|[÷×−+\(\)])/g);    
    
    while(numbers.length > 1){

        let priorityExpressionsIndex = -1;
        let isHavePriorityExpression = false;
         
        for (let j = 0; j < opperators.length; j++) {

            let symbol = opperators[j];

            if(symbol == "÷"  ||
               symbol == "×"  ||
               symbol == "×−" ||
               symbol == "÷−"){
                    
                priorityExpressionsIndex = j;
                isHavePriorityExpression = true;
                break;
            }
                
        }

        if(!isHavePriorityExpression){
            priorityExpressionsIndex = 0;
        }


        let opperator = opperators[priorityExpressionsIndex];
        let firstNum = numbers[priorityExpressionsIndex];
        let secondNum = numbers[priorityExpressionsIndex + 1];

        numbers[priorityExpressionsIndex] = doArithmeticalOperation(opperator, firstNum, secondNum);

        numbers.splice(priorityExpressionsIndex + 1, 1);
        opperators.splice(priorityExpressionsIndex, 1);

    }
    
    return numbers[0].toString().replace(".", ",").replace("-","−");
    
}

function doInBracketOpperations(input){
    
    let bracketOpenIndex = -1;
    let bracketCloseIndex = -1;
    let isHaveBrackets = true;
    let isHaveOpenBracket;
 
    while(isHaveBrackets){

        isHaveBrackets = false;
        for (let i = 0; i < input.length; i++) {
            if(input[i] == "("){
                bracketOpenIndex = i;
                isHaveOpenBracket = true;
            }

            if(input[i] == ")"){
                bracketCloseIndex = i;
                isHaveBrackets = isHaveOpenBracket;
                break;
            }
                
        }
        
        if(bracketOpenIndex != -1 && bracketCloseIndex != -1 && isHaveBrackets){
        
            let expresionInBracket = input.substring(bracketOpenIndex+1, bracketCloseIndex);
            let inBracketResult = calculateResult(expresionInBracket);
            

            input = input.replace(`(${expresionInBracket})`, inBracketResult)
        }
    }

    lastOpperation=input;

    return input;
}



function doArithmeticalOperation(opperator, firstNum, secondNum ){

    let result;
    let a = new bigDecimal(firstNum);
    let b = new bigDecimal(secondNum);

    switch (opperator){
        case "÷":
            result = a.divide(b);
            break;
        case "×":
            result = a.multiply(b);
            break;
        case "−":
            result = a.subtract(b);
            break;
        case "+":
            result = a.add(b);
            break;
        case "×−":
            result = a.multiply(b.negate());
            break;
        case "÷−":
            result = a.divide(b.negate());
            break;
        default:
            break;
    }
    return (+result.value).toString();
           
}


// INPUT FUNCTIONS //

function onBracket(e){
    let input = document.getElementById("result").value;

    if(e == "("){

        if(input == 0){
            document.getElementById("result").value = "(";      
        }else{
            document.getElementById("result").value += "(";
        }

    }else if(e == ")"){

        if(input.length == 1){
           return;
        }
        document.getElementById("result").value += ")";

    }
}



function onDecimalSeparator(){

    let input = document.getElementById("result").value;


    let lastSymb = input[input.length - 1];
    let digitArr = ["1","2","3","4","5","6","7","8","9","0"];


    for (let i = 1; i < input.length; i++) {

        currentSymb = input[input.length - i];
        
        if(currentSymb == ","){
            return
        }
        
        if(isContain([currentSymb, arithmeticOperators])){
            break;
        }

    }



    if(isContain([lastSymb, digitArr])){
        document.getElementById("result").value += ","; 
    }


}



function clearAll (){
    document.getElementById("result").value = 0;
    document.getElementById("lastExpresion").value = "";
    lastOpperation = undefined;
}


function doDel() {
    let input = document.getElementById("result").value;


    if (input.length == 1   || input == "NaN" || 
        input == "Infinity" || input == "Undefined") {
        
        
        document.getElementById("result").value = 0;
        return;
    }

    let result = "";
    for (let i = 0; i < input.length - 1; i++) {
        result += input[i];
    }

    document.getElementById("result").value = result;

}

function onNumber(num){
    let input = document.getElementById("result").value;

    if(input == 0){
        document.getElementById("result").value = num;
        return;
    }

    document.getElementById("result").value += num;
}


function onArithmeticOperator(e){

    let input = document.getElementById("result").value;

    let arithmeticOperators = ["÷", "×", "−", "+", "("];
    let lastSymb = input[input.length - 1];
    let secondLastSymb = input[input.length - 2];
    

    switch (e){
        
        case "+":

            if(isContain([secondLastSymb, arithmeticOperators]) && isContain([lastSymb, arithmeticOperators])){

                doubleDel(input);

            }else if(isContain([lastSymb, arithmeticOperators])){

                doDel();
                
            }
            document.getElementById("result").value += "+";
            break;
        case "−":

            if (lastSymb == "0" && input.length == 1) {

                document.getElementById("result").value = "−";
                return;

            }else if(lastSymb == "+" || lastSymb == "−"){

                doDel();
            
            }
            
            document.getElementById("result").value += "−";
            
            break;
        case "×":

            if(isContain([secondLastSymb, arithmeticOperators]) && isContain([lastSymb, arithmeticOperators])){

                doubleDel(input);

            }else if(isContain([lastSymb, arithmeticOperators])){
                
                doDel();

            }

            document.getElementById("result").value += "×";

            break;
        case "÷":
            if(isContain([secondLastSymb, arithmeticOperators]) && isContain([lastSymb, arithmeticOperators])){

                doubleDel(input);

            }else if(isContain([lastSymb, arithmeticOperators])){
                
                doDel();
                
            }

            document.getElementById("result").value += "÷";
            
            break;

        default:
            break;
    }
       
}

//HELPER FUNCTIONS//


function isContain([item, arr]){
    
    for (let i = 0; i < arr.length; i++) {

        if(arr[i] === item){
            return true;
        }
        
    }

    return false;
}

function doubleDel(input) {

    if (input.length == 1) {
        document.getElementById("result").value = 0;
        return;
    }

    let result = "";
    for (let i = 0; i < input.length - 2; i++) {
        result += input[i];
    }

    document.getElementById("result").value = result;

}


function scrollRight(){

    requestAnimationFrame(() =>{
        const input = document.getElementById("result");
        input.scrollLeft = input.scrollWidth;
    });


}