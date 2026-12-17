function squareDigits(num: number): number{
    let result = "";
    for(const digit of String(num)) {
        const n = Number(digit);
        const square = n * n;
        result = result + String(square);
    }
    return Number(result);
}
console.log(squareDigits(9119));