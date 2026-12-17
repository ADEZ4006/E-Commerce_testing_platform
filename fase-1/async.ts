function wait(ms: number): Promise<void> {
    return new Promise((resolve) => {setTimeout(resolve, ms);} );
}
async function main() {
    console.log("Buscando producto...");
    await wait(1000);
    console.log("Llego: Camisa Negra");
}

main();