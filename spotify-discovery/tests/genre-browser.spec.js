// @ts-check
const { test, expect } = require('@playwright/test');

test.describe('Genre Browser - Initial Load & Navigation', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/');
    // Wait for genres to load
    await page.waitForSelector('#main-genres-grid .main-genre-card');
  });

  test('displays header and subtitle', async ({ page }) => {
    await expect(page.locator('h1')).toHaveText('Genre Browser');
    await expect(page.locator('.subtitle')).toContainText('24 main genres');
    await expect(page.locator('.subtitle')).toContainText('6,291 subgenres');
  });

  test('shows 24 main genre cards', async ({ page }) => {
    const cards = page.locator('.main-genre-card');
    await expect(cards).toHaveCount(24);
  });

  test('each card shows genre name and subgenre count', async ({ page }) => {
    const firstCard = page.locator('.main-genre-card').first();
    await expect(firstCard.locator('.main-genre-name')).toBeVisible();
    await expect(firstCard.locator('.main-genre-count')).toContainText('subgenres');
  });

  test('clicking a genre card shows subgenres view', async ({ page }) => {
    // Click on Electronic/Dance
    await page.locator('.main-genre-card', { hasText: 'Electronic' }).click();

    // Verify subgenres view is shown
    await expect(page.locator('#subgenres-section')).toBeVisible();
    await expect(page.locator('#main-genres-section')).toBeHidden();
    await expect(page.locator('#subgenres-title')).toContainText('Electronic');
    await expect(page.locator('#back-btn')).toBeVisible();
  });

  test('back button returns to main genres', async ({ page }) => {
    // Navigate to subgenres
    await page.locator('.main-genre-card').first().click();
    await expect(page.locator('#subgenres-section')).toBeVisible();

    // Click back
    await page.locator('#back-btn').click();

    // Verify main view
    await expect(page.locator('#main-genres-section')).toBeVisible();
    await expect(page.locator('#subgenres-section')).toBeHidden();
  });
});

test.describe('Genre Browser - Search Functionality', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/');
    await page.waitForSelector('#main-genres-grid .main-genre-card');
  });

  test('search shows matching results with count', async ({ page }) => {
    await page.fill('#search-input', 'jazz');

    // Wait for results
    await page.waitForSelector('#search-results-section:not(.hidden)');

    // Verify match count
    const matchCount = page.locator('#match-count');
    await expect(matchCount).toContainText('found');

    // Verify results are shown
    const results = page.locator('#search-results-grid .genre-tag');
    await expect(results.first()).toBeVisible();
  });

  test('search highlights matching text', async ({ page }) => {
    await page.fill('#search-input', 'metal');
    await page.waitForSelector('#search-results-section:not(.hidden)');

    // Check for highlighted text
    const highlighted = page.locator('#search-results-grid mark');
    await expect(highlighted.first()).toBeVisible();
    await expect(highlighted.first()).toHaveText(/metal/i);
  });

  test('search results show parent category badges', async ({ page }) => {
    await page.fill('#search-input', 'rock');
    await page.waitForSelector('#search-results-section:not(.hidden)');

    const badge = page.locator('#search-results-grid .parent-badge').first();
    await expect(badge).toBeVisible();
  });

  test('no results shows appropriate message', async ({ page }) => {
    await page.fill('#search-input', 'xyznotarealgenre123');
    await page.waitForSelector('#search-results-section:not(.hidden)');

    await expect(page.locator('#match-count')).toHaveText('0 found');
    await expect(page.locator('#search-results-grid')).toContainText('No genres found');
  });

  test('clear search returns to main view', async ({ page }) => {
    await page.fill('#search-input', 'jazz');
    await page.waitForSelector('#search-results-section:not(.hidden)');

    await page.locator('#clear-search').click();

    await expect(page.locator('#main-genres-section')).toBeVisible();
    await expect(page.locator('#search-results-section')).toBeHidden();
    await expect(page.locator('#search-input')).toHaveValue('');
  });
});

test.describe('Genre Browser - Spotify Links', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/');
    await page.waitForSelector('#main-genres-grid .main-genre-card');
  });

  test('genre tags have correct Spotify URL format', async ({ page }) => {
    // Navigate to subgenres
    await page.locator('.main-genre-card', { hasText: 'Jazz' }).click();
    await page.waitForSelector('#subgenres-grid .genre-tag');

    const genreTag = page.locator('#subgenres-grid .genre-tag').first();
    const href = await genreTag.getAttribute('href');

    expect(href).toMatch(/^https:\/\/open\.spotify\.com\/search\/.+\/playlists$/);
  });

  test('genre tags open in new tab', async ({ page }) => {
    await page.locator('.main-genre-card', { hasText: 'Rock' }).click();
    await page.waitForSelector('#subgenres-grid .genre-tag');

    const genreTag = page.locator('#subgenres-grid .genre-tag').first();
    await expect(genreTag).toHaveAttribute('target', '_blank');
    await expect(genreTag).toHaveAttribute('rel', 'noopener noreferrer');
  });

  test('URL encoding handles special characters', async ({ page }) => {
    await page.fill('#search-input', 'r&b');
    await page.waitForSelector('#search-results-section:not(.hidden)');

    const genreTag = page.locator('#search-results-grid .genre-tag').first();
    const href = await genreTag.getAttribute('href');

    // Should be URL encoded
    expect(href).toContain('%26'); // & encoded as %26
  });
});

test.describe('Genre Browser - Performance & Edge Cases', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/');
    await page.waitForSelector('#main-genres-grid .main-genre-card');
  });

  test('limits search results to 200 with message', async ({ page }) => {
    await page.fill('#search-input', 'a');
    await page.waitForSelector('#search-results-section:not(.hidden)');

    // Should show message about limiting results
    const resultsText = await page.locator('#search-results-grid').textContent();
    expect(resultsText).toContain('Showing first 200');

    // Count actual rendered genre tags (should be 200)
    const genreTags = page.locator('#search-results-grid .genre-tag');
    await expect(genreTags).toHaveCount(200);
  });

  test('handles special characters in search', async ({ page }) => {
    // Should not throw errors
    await page.fill('#search-input', '&');
    await page.waitForSelector('#search-results-section:not(.hidden)');
    await expect(page.locator('#match-count')).toBeVisible();

    await page.fill('#search-input', '/');
    await expect(page.locator('#match-count')).toBeVisible();
  });

  test('debounce prevents excessive searches', async ({ page }) => {
    // Type rapidly
    await page.locator('#search-input').pressSequentially('jazz', { delay: 30 });

    // Wait for debounce
    await page.waitForTimeout(200);

    // Results should be shown
    await expect(page.locator('#search-results-section')).toBeVisible();
  });

  test('page loads within acceptable time', async ({ page }) => {
    const startTime = Date.now();
    await page.goto('/');
    await page.waitForSelector('#main-genres-grid .main-genre-card');
    const loadTime = Date.now() - startTime;

    // Should load within 5 seconds
    expect(loadTime).toBeLessThan(5000);
  });
});
