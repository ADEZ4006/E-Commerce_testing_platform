import { test, expect } from '@playwright/test';
test('el catalogo carga y lista productos', async ({ page }) => {
    await page.goto('/');
    await expect(page.getByText('Camisa Negra')).toBeVisible();
    await expect(page.getByText('Gorra Roja')).toBeVisible();
});
test('abrir el detalle de un producto', async ({ page }) => {
    await page.goto('/producto/1')
    await expect(page.getByText('Camisa Negra')).toBeVisible();
});
test('producto inexistente da 404', async({ page }) =>{
    const respuesta = await page.goto('/producto/999')
    expect(respuesta?.status()).toBe(404);
});