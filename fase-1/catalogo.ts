interface Producto {
    id: number;
    nombre: string;
    precio: number;
    stock: number;
}

const productos: Producto[] = [
    {id: 1, nombre: "Camisa Negra", precio: 25, stock: 5 },
    {id: 2, nombre: "Pantalon Azul", precio: 40, stock: 0 },
    {id: 3, nombre: "Gorra Roja", precio: 15, stock: 3}
];

console.log(`Nombres: ${productos.map((p) => p.nombre).join(", ")}`);
console.log(`Con stock: ${productos.filter((p) => p.stock > 0).length}`);
const encontrado = productos.find((p) => p.id === 2);
console.log(`El #2 es: ${encontrado?.nombre}`);