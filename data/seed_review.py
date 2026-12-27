"""Ambiguous figures. Anything listed here is NOT used as a headline, NOT ranked, NOT put in schema.org Offers and NOT in prices.csv.
It is still shown on the tool page, clearly labeled 'under review', with the vendor's exact wording and the reason.
Remove an entry only after the number has been verified by a human on the vendor's own page."""
REVIEW = {
    "tripo": {
        "reason": "The Pro and Max cards show $20 and $90 a month (still so on 2026-12-27, after the Christmas sale ended), but the same cards say '$0.16 per model' and '$0.09 per model', which do not match those prices, and both cards list the same figure for monthly and yearly billing, so the regular plan price is unclear. Tripo's headline cost is the pay-as-you-go API price.",
        "costs": [],
        "plans": ["pro", "max"],
    },
    "synthesia": {
        "reason": "The plan card says 'Studio video up to ~150 min' for 1,250 credits, while the FAQ says about 100 credits per finished minute (about 12.5 min). Both cannot be right, so no cost per minute is shown until this is checked.",
        "costs": ["studio_starter_m", "studio_starter_a"],
        "plans": [],
    },
    "pictory": {
        "reason": "Pictory's page shows promotional annual prices ('Was $29', 'Was $59', 'Was $199' under a 'Limited Offer: 40% Off Pro Annual' banner with no end date; on 2026-12-05 it showed a 'Product Hunt Special' instead), so the annual figures are not used as headline or in rankings.",
        "costs": ["starter_a_min", "pro_a_min"],
        "plans": ["starter_a", "starter_m", "pro_a", "teams_a"],
    },
    "vidu": {
        "reason": "On Vidu's pricing page the Ultimate plan card and the compare table disagree on price and credits ($95.83/month with 20,000 credits versus $191.67/month with 10,000 or 8000 credits). Its Q4 540P rate of 2 credits per second is quoted on the Free card, and the page does not say it is the same on paid plans, so no Vidu unit cost is ranked or used as a headline.",
        "costs": ["std_a_540"],
        "plans": ["ultimate_a"],
    },
    "wan": {
        "reason": "Wan's app page shows two prices per plan (for example US$5 and $10 billed yearly) without making clear which is monthly billing and which is yearly, so the plan prices are shown only as quoted and not ranked. Wan's headline cost is the API price, which is separate.",
        "costs": [],
        "plans": ["pro", "premium"],
    },
}
