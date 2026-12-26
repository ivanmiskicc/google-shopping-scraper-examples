import { ApifyClient } from 'apify-client';

const token = process.env.APIFY_TOKEN;
if (!token) {
    console.error('Set APIFY_TOKEN in your environment first.');
    process.exit(1);
}

const client = new ApifyClient({ token });

const run = await client.actor('miskic/google-shopping-scraper').call({
    queries: ['sony wh-1000xm5'],
    country: 'us',
    maxResults: 10,
    includeSellers: true,
    onlyPriceChanges: true,
    monitorName: 'headphones-us-daily',
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(JSON.stringify(items, null, 2));
