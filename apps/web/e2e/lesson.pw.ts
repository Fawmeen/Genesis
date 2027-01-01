import {test,expect} from "@playwright/test";
test("wrong direction, alternative and restoration",async({page})=>{
 await page.goto("/");
 await page.getByText("Start lesson").click();
 await page.getByText("Go left",{exact:true}).click();
 await expect(page.locator("aside")).toContainText("target to 8");
 await page.getByText("Continue original search").click();
 await expect(page.locator("aside")).toHaveCount(0);
 await expect(page.getByRole("heading",{name:"Step 2"})).toBeVisible();
 await expect(page.locator("article > .target")).toHaveText(/^Target 23\b/);
 await page.getByText("Found it").click();
 await expect(page.locator("article")).toContainText("Match at index 5");
});
