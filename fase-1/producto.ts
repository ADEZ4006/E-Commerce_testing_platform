function buscarProducto(id: number): Promise<string> {
    return new Promise((resolve) => {
    setTimeout(() => resolve("Camisa Negra"), 1000);
});
}
async function main() {
    const producto = await buscarProducto(1);
    console.log(`Llego: ${producto} #1`);
}

main();