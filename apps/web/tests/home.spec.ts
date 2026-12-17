import { test, expect } from "@playwright/test"

test("homepage loads with correct title and content", async ({ page }) => {
  await page.goto("/")
  await expect(page).toHaveTitle("DSC Monorepo Template")
  await expect(page.locator("h1")).toHaveText("DSC Monorepo Template")
  await expect(page.locator("p")).toHaveText(
    "Data science and intelligence application - Next.js App Router frontend",
  )
})
