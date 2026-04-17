#!/usr/bin/env python3
"""Generate Dandeli competitor resort review pages for Adventure First SEO."""

import os

BASE_DIR = "/Users/manjunath/adventure 1st"

RESORTS = [
    # ── PREMIUM ──────────────────────────────────────────────────────────────
    {
        "name": "Whistling Woodzs Jungle Resort",
        "slug": "whistling-woodzs-dandeli",
        "location": "Badgund Village, Dandeli",
        "category": "Premium",
        "hero": "assets/jungle-edge.jpg",
        "price": "₹3,500–₹7,000/person/night (approx.)",
        "known_for": "dense jungle setting, comfortable cottages, quality in-house food",
        "intro": "Whistling Woodzs Jungle Resort is one of Dandeli's most talked-about premium jungle resorts, set in Badgund Village near the Dandeli Wildlife Sanctuary. The property is known for its deep-forest atmosphere, well-maintained cottages, and reliable in-house dining that guests frequently praise.",
        "para2": "The resort draws its name from the chorus of birds and wildlife sounds that fill the surrounding forest. It is a popular pick for weekend getaways from Bangalore and Goa, particularly for travellers who prefer a quieter, more immersive jungle experience over a large commercial resort. Activities include guided jungle walks, optional river rafting on the Kali River, and local sightseeing tours.",
        "highlights": [
            "Located in Badgund Village near Dandeli Wildlife Sanctuary",
            "Comfortable jungle cottages with in-house kitchen and quality meals",
            "Popular for birdwatching and guided nature trails",
            "Easy access to Kali River rafting and safari starting points",
            "Well-reviewed on major online booking platforms",
            "Good option for groups wanting a quieter, forest-immersed stay"
        ],
        "faqs": [
            ("Where is Whistling Woodzs located?", "Whistling Woodzs Jungle Resort is in Badgund Village, Dandeli, Karnataka — a quiet hamlet near the Dandeli Wildlife Sanctuary. It is approximately 5–8 km from Dandeli town."),
            ("What activities are available at Whistling Woodzs?", "Activities include jungle walks, birding trails, nature tours, and optional add-ons like river rafting on the Kali River and jungle safari. Activity packages can be arranged through the resort."),
            ("What is the price at Whistling Woodzs Dandeli?", "Rates typically range from ₹3,500 to ₹7,000 per person per night depending on season, package type, and group size. Always check directly with the resort for current pricing."),
            ("Is there a better-value alternative to Whistling Woodzs?", "Yes — Adventure First offers all-inclusive packages starting at ₹1,400/person at three properties (Jungle Edge, River Point, Nadi Teera) with meals, activities, and sightseeing all included. WhatsApp +91 86609 12218 for rates."),
        ],
    },
    {
        "name": "Old Magazine House",
        "slug": "old-magazine-house-dandeli",
        "location": "Ganeshgudi, Dandeli (Jungle Lodges & Resorts)",
        "category": "Premium Heritage",
        "hero": "assets/jungle-path.jpg",
        "price": "₹4,000–₹9,000/person/night (approx.)",
        "known_for": "colonial-era heritage building, inside forest reserve, premium experience",
        "intro": "Old Magazine House is one of Dandeli's most iconic and historically significant stays. Managed by Jungle Lodges & Resorts (a Karnataka government enterprise), this heritage property was originally a British-era ammunition storage house and is located deep inside the Anshi-Dandeli Tiger Reserve near Ganeshgudi.",
        "para2": "The property offers a rare experience of staying inside a protected forest reserve, with wildlife sightseeing, bird watching, and nature immersion being the core draw. It is one of the few places in Karnataka where guests can genuinely experience the forest at night — with sounds of the wild right outside their room. Due to its location inside the reserve, it is heavily regulated and usually requires advance booking.",
        "highlights": [
            "Located inside the Anshi-Dandeli Tiger Reserve — a truly immersive forest stay",
            "Heritage colonial-era building with unique historical character",
            "Managed by Jungle Lodges & Resorts (Karnataka Government)",
            "Excellent for wildlife sightseeing, birding, and nature photography",
            "One of the most unique accommodation experiences in Karnataka",
            "Limited rooms — advance booking usually required"
        ],
        "faqs": [
            ("Where is Old Magazine House in Dandeli?", "Old Magazine House is near Ganeshgudi village, located inside the Anshi-Dandeli Tiger Reserve. It is managed by Jungle Lodges & Resorts, the Karnataka government tourism body."),
            ("How do I book Old Magazine House?", "Old Magazine House is bookable through the Jungle Lodges & Resorts website or their booking office. Given its popularity and limited rooms, advance booking — especially for peak season — is strongly recommended."),
            ("What is special about Old Magazine House?", "It is a colonial-era British building inside a protected forest reserve. The heritage character, deep-forest location, and genuine wildlife immersion make it unlike any standard resort. It appeals to serious nature lovers and wildlife enthusiasts."),
            ("Is Adventure First a good alternative to Old Magazine House?", "If you want a riverside or jungle cottage experience with all-inclusive packages, Adventure First's Jungle Edge and River Point properties offer excellent value from ₹1,400/person with meals and activities included."),
        ],
    },
    {
        "name": "Bison River Resort",
        "slug": "bison-river-resort-dandeli",
        "location": "Ganeshgudi, Dandeli",
        "category": "Premium",
        "hero": "assets/nadi-teera-hero.jpg",
        "price": "₹3,000–₹6,000/person/night (approx.)",
        "known_for": "riverside location near wildlife sanctuary, bison sightings, nature activities",
        "intro": "Bison River Resort is a well-regarded premium resort near Ganeshgudi, positioned close to the Kali River and the Dandeli Wildlife Sanctuary. The resort takes its name from the Indian Gaur (commonly called Bison), which is one of the most frequently sighted large animals in the Dandeli forest area.",
        "para2": "The property offers a river-facing experience with forest views, and is well-suited for travellers who want comfortable accommodation while being close to wildlife zones. Sightseeing, jungle safari, and river activities are easily accessible. The Ganeshgudi area is particularly known for excellent birding and wildlife density.",
        "highlights": [
            "Located near Ganeshgudi, close to Dandeli Wildlife Sanctuary",
            "River-facing property with forest surroundings",
            "Good access to jungle safari and wildlife sightseeing",
            "Named after the Indian Gaur — frequently sighted in the area",
            "Popular with wildlife enthusiasts and birdwatchers",
            "Close to Kali River for optional rafting add-ons"
        ],
        "faqs": [
            ("Where is Bison River Resort in Dandeli?", "Bison River Resort is located near Ganeshgudi village in Dandeli, Karnataka. Ganeshgudi is approximately 12–15 km from Dandeli town and sits near the Kali River and wildlife sanctuary."),
            ("What wildlife can be seen near Bison River Resort?", "The Ganeshgudi area is home to Indian Gaur (Bison), elephants, leopards, crocodiles, and over 300 bird species including the rare Malabar Pied Hornbill."),
            ("How much does Bison River Resort cost?", "Rates vary by season and package, typically ranging from ₹3,000 to ₹6,000 per person per night. Contact the resort directly for current packages and group rates."),
            ("What is a good Dandeli resort alternative near the river?", "Adventure First's River Point and Nadi Teera are excellent riverside alternatives with all-inclusive packages from ₹1,400/person including meals, activities, sightseeing and bonfire. WhatsApp +91 86609 12218 to book."),
        ],
    },
    {
        "name": "Kali Adventure Camp",
        "slug": "kali-adventure-camp-dandeli",
        "location": "Dandeli (Jungle Lodges & Resorts)",
        "category": "Premium Adventure",
        "hero": "assets/river-games.jpg",
        "price": "₹3,500–₹7,500/person/night (approx.)",
        "known_for": "government-run adventure camp, river rafting focus, Kali River activities",
        "intro": "Kali Adventure Camp is a government-managed adventure resort operated by Jungle Lodges & Resorts, Karnataka. Positioned directly on or near the Kali River, it is designed primarily as an adventure activity hub with a strong focus on white-water rafting, kayaking, and jungle activities.",
        "para2": "As a Jungle Lodges & Resorts property, Kali Adventure Camp appeals to travellers who prefer a government-certified, regulated experience with professional guides and activity management. It is a popular choice for school trips, corporate groups, and adventure-focused visitors. The camp-style accommodation gives it a more immersive outdoor feel compared to standard cottages.",
        "highlights": [
            "Operated by Jungle Lodges & Resorts (Karnataka Government)",
            "Strong focus on Kali River adventure activities — rafting, kayaking",
            "Camp-style accommodation for an immersive outdoor experience",
            "Professional guides and certified activity management",
            "Popular with school groups, colleges, and corporate teams",
            "Regulated access to Dandeli Wildlife Sanctuary zones"
        ],
        "faqs": [
            ("Who runs Kali Adventure Camp?", "Kali Adventure Camp is operated by Jungle Lodges & Resorts, the Karnataka government's ecotourism enterprise. It is one of the officially managed adventure camps in the Dandeli region."),
            ("What activities does Kali Adventure Camp offer?", "The camp focuses on river activities including white-water rafting on the Kali River, kayaking, coracle rides, jungle safaris, and trekking. Packages are typically activity-centric."),
            ("Is Kali Adventure Camp good for groups?", "Yes, it is popular for school trips, student groups, and corporate outings due to its professional activity management and group-friendly packages."),
            ("What is a private alternative to Kali Adventure Camp in Dandeli?", "Adventure First operates three private resort properties — Jungle Edge, River Point, and Nadi Teera — offering all-inclusive packages with rafting add-ons from ₹1,400/person. Ideal for groups who want more personalised service. Call +91 86609 12218."),
        ],
    },
    {
        "name": "Starling River Resort",
        "slug": "starling-river-resort-dandeli",
        "location": "Dandeli, Karnataka",
        "category": "Premium",
        "hero": "assets/nadi-teera-hero.jpg",
        "price": "₹3,000–₹6,500/person/night (approx.)",
        "known_for": "riverside location, birdwatching, peaceful atmosphere",
        "intro": "Starling River Resort is a riverside property in Dandeli named after the colourful starling birds that inhabit the forests and riverbanks of the region. The resort is positioned for guests who prioritise a calm, nature-immersed stay with easy river access and good birdwatching opportunities.",
        "para2": "Dandeli is one of India's premier birdwatching destinations, home to over 300 species including rare species like the Malabar Pied Hornbill, Indian Pitta, and various kingfisher species. Starling River Resort's riverside setting makes it particularly well-suited for early morning bird observation walks.",
        "highlights": [
            "Riverside location ideal for nature walks and birdwatching",
            "Peaceful, low-crowd atmosphere — good for relaxation-focused trips",
            "Named after the beautiful starling birds found in Dandeli forests",
            "Close to Kali River for optional water sports",
            "Good for couples, nature photographers, and birding enthusiasts",
            "Accessible from both Bangalore and Goa"
        ],
        "faqs": [
            ("What is Starling River Resort known for?", "Starling River Resort is known for its riverside setting, peaceful atmosphere, and proximity to excellent birdwatching spots in Dandeli. It appeals to nature lovers and those seeking a quiet retreat."),
            ("Is Dandeli good for birdwatching?", "Yes. Dandeli is one of Karnataka's top birdwatching destinations with 300+ species recorded. The Kali River corridor, forest trails, and riverside areas are excellent for spotting hornbills, kingfishers, eagles, and migratory species."),
            ("What are the rates at Starling River Resort?", "Rates typically range from ₹3,000 to ₹6,500 per person per night depending on package and season. Check directly with the resort for current availability."),
            ("Is there a budget-friendly riverside resort in Dandeli?", "Yes — Adventure First's River Point and Nadi Teera are popular riverside resorts with all-inclusive packages from ₹1,400/person including meals, activities, bonfire and sightseeing."),
        ],
    },
    {
        "name": "Avadale Dandeli",
        "slug": "avadale-dandeli",
        "location": "Dandeli, Karnataka (Heritage River Resort)",
        "category": "Premium Heritage",
        "hero": "assets/jungle-path.jpg",
        "price": "₹4,000–₹8,000/person/night (approx.)",
        "known_for": "heritage property, river views, boutique experience",
        "intro": "Avadale Dandeli is a heritage river resort that brings together colonial-era character and a riverside setting in one boutique property. It is one of Dandeli's more distinctive stays — smaller in scale than large commercial resorts but with a personality and charm that appeals to travellers looking for something beyond a standard jungle cottage.",
        "para2": "Heritage resorts in Dandeli are rare, making Avadale a sought-after option for those who appreciate character-filled architecture, curated experiences, and a sense of history in their accommodation. The river proximity adds to its appeal, offering scenic views and easy access to water-based activities.",
        "highlights": [
            "Heritage property with distinctive colonial-era character",
            "Boutique scale — more intimate than large commercial resorts",
            "River-facing setting with scenic views",
            "Curated experience suited to discerning travellers",
            "Good for couples seeking a characterful romantic getaway",
            "Close to Kali River activities and Dandeli sightseeing spots"
        ],
        "faqs": [
            ("What kind of resort is Avadale Dandeli?", "Avadale Dandeli is a heritage river resort with a boutique character. It is known for its colonial-era aesthetic and riverside setting, making it one of the more distinctive accommodation options in Dandeli."),
            ("Is Avadale Dandeli good for couples?", "Yes. The heritage character, riverside setting, and boutique scale make Avadale Dandeli a good choice for couples seeking a romantic and unique Dandeli experience."),
            ("What are the rates at Avadale Dandeli?", "Heritage properties like Avadale are typically priced between ₹4,000 and ₹8,000 per person per night. Confirm current rates directly with the property as pricing varies by season."),
            ("What is a good affordable Dandeli couple resort?", "Adventure First's Nadi Teera is one of the most popular romantic riverside resorts in Dandeli with all-inclusive 2N3D packages from ₹3,600/person. WhatsApp +91 86609 12218 to check availability."),
        ],
    },
    {
        "name": "Century Resort",
        "slug": "century-resort-dandeli",
        "location": "Dandeli, Karnataka",
        "category": "Premium",
        "hero": "assets/jungle-night.jpg",
        "price": "₹4,000–₹9,000/person/night (approx.)",
        "known_for": "Maharaja Tents, luxury glamping experience",
        "intro": "Century Resort in Dandeli is best known for its signature Maharaja Tents — a luxury glamping concept that brings together the romance of canvas living with modern comforts. The resort has carved a niche among travellers who want a premium outdoor experience without giving up air conditioning, proper beds, and quality meals.",
        "para2": "The Maharaja Tent concept takes inspiration from the grand tented camps of Indian royalty and reimagines it for the modern traveller. Each tent is spacious, well-furnished, and set within natural surroundings that give guests a genuine sense of being in the forest. Century Resort appeals particularly to those celebrating special occasions — honeymoons, anniversaries, or milestone events — who want something more theatrical than a standard room.",
        "highlights": [
            "Iconic Maharaja Tents — luxury glamping in the Dandeli jungle",
            "Spacious, well-furnished tents with modern amenities",
            "Unique experience for celebrations, honeymoons and anniversaries",
            "Forest surroundings with curated ambiance",
            "In-house dining and activity packages available",
            "One of the few glamping options in Karnataka's forest zone"
        ],
        "faqs": [
            ("What are Maharaja Tents at Century Resort?", "Maharaja Tents are luxury canvas tents inspired by Indian royal camps. They offer spacious interiors, proper beds, and modern amenities — giving guests a premium glamping experience inside Dandeli's forest environment."),
            ("Is Century Resort good for honeymoon trips?", "Century Resort's Maharaja Tents are well-regarded for romantic getaways, honeymoons, and anniversaries. The theatrical tent experience and forest setting create a memorable atmosphere."),
            ("How much does Century Resort Dandeli cost?", "Luxury glamping at Century Resort typically costs between ₹4,000 and ₹9,000 per person per night depending on the tent type, season, and package inclusions."),
            ("What is a more affordable cottage alternative in Dandeli?", "Adventure First's Jungle Edge offers A-frame jungle cottages and their Nadi Teera property has riverside cottages — both with all-inclusive packages from ₹1,400/person. Call +91 86609 12218 to book."),
        ],
    },
    {
        "name": "Fortune Woods River Resort",
        "slug": "fortune-woods-river-resort-dandeli",
        "location": "Mainal Village, Dandeli",
        "category": "Premium",
        "hero": "assets/river-point.jpg",
        "price": "₹2,500–₹6,000/person/night (approx.)",
        "known_for": "riverside location in Mainal Village, forest views, activity packages",
        "intro": "Fortune Woods River Resort is located in Mainal Village, a smaller settlement within the greater Dandeli area, offering a riverside forest stay that combines natural surroundings with comfortable accommodation. The resort is positioned for travellers who want an authentic Dandeli experience away from the more crowded zones near Dandeli town.",
        "para2": "Mainal Village's setting gives Fortune Woods a quieter, more local feel compared to resorts closer to main roads. The river proximity allows for water-based activities, and the surrounding forest is good for birding and nature walks. It caters to families, couples, and groups looking for a riverside holiday.",
        "highlights": [
            "Located in Mainal Village — quieter setting than central Dandeli",
            "River-facing property with forest surroundings",
            "Suitable for families, couples, and small groups",
            "Nature walks, birding, and river activities available",
            "More secluded atmosphere compared to resort-heavy areas",
            "Accessible from Dandeli town and major route from Hubli"
        ],
        "faqs": [
            ("Where is Fortune Woods River Resort in Dandeli?", "Fortune Woods River Resort is in Mainal Village, near Dandeli in Uttara Kannada district, Karnataka. Mainal is a smaller village within the Dandeli forest zone."),
            ("Is Fortune Woods River Resort good for families?", "Yes, the riverside setting and open property layout make it suitable for families. The peaceful village atmosphere and available activities make it a practical family getaway option."),
            ("What activities are near Fortune Woods River Resort?", "River activities including rafting on the Kali River, jungle safari, sightseeing at Syntheri Rocks and Supa Dam, and local forest walks are all accessible from Mainal Village."),
            ("What are the best-value Dandeli resort alternatives?", "Adventure First's three properties — Jungle Edge, River Point, and Nadi Teera — offer all-inclusive packages from ₹1,400/person with meals, activities, sightseeing and bonfire. WhatsApp +91 86609 12218."),
        ],
    },
    {
        "name": "Laguna River Resort",
        "slug": "laguna-river-resort-dandeli",
        "location": "Dandeli, Karnataka",
        "category": "Premium",
        "hero": "assets/nadi-teera-hero.jpg",
        "price": "₹2,500–₹5,500/person/night (approx.)",
        "known_for": "river-facing location, water activities, weekend getaways",
        "intro": "Laguna River Resort is a riverside property in Dandeli that caters to weekend travellers and adventure seekers looking for a comfortable base close to the Kali River. The resort's river-facing setting is its primary draw, making it easy for guests to access water sports and river-based activities.",
        "para2": "As a mid-to-premium tier option, Laguna River Resort balances comfort with accessibility to Dandeli's adventure offerings. It is suitable for both relaxed family holidays and more active adventure trips depending on which activities guests choose to add to their stay.",
        "highlights": [
            "Direct river proximity — ideal for water sports enthusiasts",
            "Weekend getaway-friendly with easy booking",
            "Comfortable accommodation with activity add-ons",
            "Close to Kali River rafting and kayaking zones",
            "Good for couples, families, and small groups",
            "Mid-to-premium pricing with quality amenities"
        ],
        "faqs": [
            ("What is Laguna River Resort known for?", "Laguna River Resort is known for its river-facing location in Dandeli and its accessibility to Kali River water activities including rafting, kayaking, and coracle rides."),
            ("Is Laguna River Resort good for weekend trips?", "Yes. The resort's setup is well-suited for 1-night or 2-night weekend getaways from Bangalore, Goa, and Hubli. It offers a mix of river access and comfortable accommodation."),
            ("What are the rates at Laguna River Resort?", "Rates typically fall between ₹2,500 and ₹5,500 per person per night. Packages vary based on inclusions. Check directly with the resort for current pricing and group discounts."),
            ("What is a good riverside resort alternative in Dandeli?", "Adventure First's River Point resort sits directly on the Kali River with all-inclusive 2N3D packages from ₹1,400/person including meals, activities, sightseeing and bonfire."),
        ],
    },
    {
        "name": "Riverpoint Resort Dandeli",
        "slug": "riverpoint-resort-dandeli",
        "location": "Dandeli, Karnataka",
        "category": "Premium",
        "hero": "assets/river-point.jpg",
        "price": "₹2,500–₹6,000/person/night (approx.)",
        "known_for": "riverside camping, water sports, adventure packages",
        "intro": "Riverpoint Resort in Dandeli is a riverside adventure property known for its direct Kali River access and comprehensive water sports packages. The resort appeals to groups and adventure seekers who want to combine comfortable accommodation with an activity-heavy Dandeli experience.",
        "para2": "Riverside resorts in Dandeli are among the most popular choices because the Kali River is the focal point of most Dandeli adventures — from white-water rafting to coracle rides and sunset boat trips. A riverfront property gives guests direct access to these activities without long transfers.",
        "highlights": [
            "Direct Kali River frontage for immediate water sport access",
            "Adventure packages including rafting and kayaking",
            "Good for groups wanting activity-heavy itineraries",
            "River view accommodation with nature surroundings",
            "Close to Dandeli Wildlife Sanctuary for safari add-ons",
            "Popular for weekend groups and college trips"
        ],
        "faqs": [
            ("Is Riverpoint Resort the same as Adventure First's River Point?", "They are different properties. Adventure First's River Point is a riverside camp managed by Adventure First Dandeli, offering all-inclusive 2N3D packages from ₹1,400/person with meals, activities, bonfire and sightseeing."),
            ("What activities does Riverpoint Resort offer?", "River activities including rafting, kayaking, coracle rides, and jungle safari packages are typically available. Check with the resort for current activity offerings and pricing."),
            ("How do I book a riverside resort in Dandeli?", "Adventure First's River Point can be booked directly via WhatsApp at +91 86609 12218. The all-inclusive package starts at ₹1,400/person and covers accommodation, 3 meals/day, activities, and 4 sightseeing spots."),
            ("Which Dandeli river resort is best value?", "Adventure First's River Point offers direct Kali River access with all-inclusive pricing from ₹1,400/person — one of the best-value riverside stays in Dandeli. WhatsApp +91 86609 12218 to check availability."),
        ],
    },

    # ── MID-RANGE ────────────────────────────────────────────────────────────
    {
        "name": "Woodpecker Exotica Resort",
        "slug": "woodpecker-exotica-resort-dandeli",
        "location": "Chapkhand Village, Dandeli",
        "category": "Mid-Range",
        "hero": "assets/jungle-edge.jpg",
        "price": "₹1,500–₹4,000/person/night (approx.)",
        "known_for": "jungle village setting, affordable comfort, birding",
        "intro": "Woodpecker Exotica Resort is a mid-range jungle stay located in Chapkhand Village, one of the smaller settlements in the Dandeli forest belt. Named after the iconic woodpecker birds common in the area, the resort offers a comfortable mid-range option for travellers who want forest immersion without premium pricing.",
        "para2": "Chapkhand Village's location gives the resort a quieter, more authentic jungle feel. The resort is popular with groups and families who want a balance between nature immersion and reasonable pricing. Woodpeckers are among the 300+ bird species found in Dandeli, making this resort well-named for birding enthusiasts.",
        "highlights": [
            "Located in quiet Chapkhand Village near Dandeli forest",
            "Good mid-range pricing for comfortable jungle stays",
            "Birding-friendly location with many species nearby",
            "Suitable for groups, families, and couples",
            "Activity packages including safari and rafting available",
            "More local, village-based feel compared to commercial resorts"
        ],
        "faqs": [
            ("Where is Woodpecker Exotica Resort?", "Woodpecker Exotica Resort is in Chapkhand Village, near Dandeli in Uttara Kannada, Karnataka. The village setting gives it a more local, immersive atmosphere."),
            ("Is Woodpecker Exotica good for birdwatching?", "Yes. The resort is named after woodpeckers for a reason — the Dandeli forest has excellent bird diversity and Chapkhand Village is a good base for early-morning birding walks."),
            ("What is the price at Woodpecker Exotica Resort?", "Mid-range pricing typically runs from ₹1,500 to ₹4,000 per person per night. Confirm current package rates directly with the resort."),
            ("What is a similar mid-range Dandeli resort with all meals included?", "Adventure First's packages start at ₹1,400/person and include accommodation, 3 meals/day, activities, sightseeing and bonfire at Jungle Edge, River Point, or Nadi Teera. WhatsApp +91 86609 12218."),
        ],
    },
    {
        "name": "Dandeli Wild Mist",
        "slug": "dandeli-wild-mist",
        "location": "Near Safari Point, Dandeli",
        "category": "Mid-Range",
        "hero": "assets/jungle-night.jpg",
        "price": "₹1,500–₹4,500/person/night (approx.)",
        "known_for": "location near safari point, wildlife access, jungle atmosphere",
        "intro": "Dandeli Wild Mist is a mid-range jungle stay strategically positioned near Dandeli's safari point — the departure area for jeep jungle safaris into the Dandeli Wildlife Sanctuary. This gives it one of the most convenient locations for guests whose primary goal is wildlife sightseeing.",
        "para2": "The 'Wild Mist' name evokes the early morning mist that settles over the Dandeli jungle — a sight familiar to anyone who has walked forest paths at dawn. The resort caters to wildlife enthusiasts, photographers, and travellers who want to maximise their time in the sanctuary rather than on the road.",
        "highlights": [
            "Located near Dandeli safari point — ideal for wildlife-focused trips",
            "Minimal travel time to jungle safari departure",
            "Good for wildlife photographers and nature enthusiasts",
            "Jungle atmosphere with morning mist and bird activity",
            "Mid-range pricing with activity package options",
            "Close to forest trails and Kali River"
        ],
        "faqs": [
            ("Why is Dandeli Wild Mist popular?", "Its proximity to the Dandeli safari starting point makes it very convenient for guests focused on wildlife sightseeing. Less time travelling to activities means more time in the forest."),
            ("Is Dandeli Wild Mist good for jungle safari?", "Yes. Being near the safari point is a significant advantage. Early morning safaris can depart quickly without long travel from the resort."),
            ("What is the price at Dandeli Wild Mist?", "Rates typically range from ₹1,500 to ₹4,500 per person per night. Package inclusions vary so confirm with the resort directly."),
            ("Which Dandeli resort includes jungle safari in the package?", "Adventure First offers optional jungle safari add-ons with their packages. Base packages start at ₹1,400/person with meals and core activities included. WhatsApp +91 86609 12218 for details."),
        ],
    },
    {
        "name": "Wild Grid Jungle Stay",
        "slug": "wild-grid-jungle-stay-dandeli",
        "location": "Pradhani Village, Dandeli",
        "category": "Mid-Range",
        "hero": "assets/jungle-edge.jpg",
        "price": "₹1,200–₹3,500/person/night (approx.)",
        "known_for": "village-based jungle stay, off-grid atmosphere, budget adventure",
        "intro": "Wild Grid Jungle Stay is located in Pradhani Village, one of the forest-edge communities within the Dandeli region. The 'off-grid' concept is reflected in its name — this property offers a more raw and natural jungle experience compared to polished resort properties.",
        "para2": "Pradhani Village has become a hub for smaller jungle stays and homestay-style accommodations catering to travellers who prefer an authentic local experience. Wild Grid appeals to younger groups, backpackers, and adventure travellers who prioritise the outdoor experience over premium amenities.",
        "highlights": [
            "Located in Pradhani Village — a genuine forest-edge community",
            "Off-grid, natural jungle atmosphere",
            "Popular with young groups, backpackers, and adventure travellers",
            "Affordable mid-range pricing",
            "Access to Kali River activities and wildlife sanctuary",
            "Local community connection and village-based experience"
        ],
        "faqs": [
            ("What is Wild Grid Jungle Stay?", "Wild Grid Jungle Stay is a forest-edge accommodation in Pradhani Village, Dandeli. It offers a more raw, natural jungle experience at accessible prices — popular with young groups and adventure travellers."),
            ("Is Pradhani Village a good location in Dandeli?", "Yes. Pradhani Village is within the Dandeli forest zone with good access to safari, river rafting, and jungle trails. Several small jungle stays are clustered in this area."),
            ("What is the price at Wild Grid Jungle Stay?", "Rates are generally in the ₹1,200 to ₹3,500 per person per night range. Confirm package inclusions and current prices directly with the property."),
            ("What are better alternatives near Pradhani Village?", "Adventure First's properties in Dandeli offer structured all-inclusive packages from ₹1,400/person with all meals, activities, sightseeing and bonfire included. Ideal for groups of all sizes. WhatsApp +91 86609 12218."),
        ],
    },
    {
        "name": "Parijat Cottages Dandeli",
        "slug": "parijat-cottages-dandeli",
        "location": "Dandeli, Karnataka",
        "category": "Mid-Range",
        "hero": "assets/jungle-path.jpg",
        "price": "₹2,000–₹5,000/person/night (approx.)",
        "known_for": "premium nature views, cottage stays, scenic setting",
        "intro": "Parijat Cottages is a mid-range cottage property in Dandeli known for offering premium nature views at a relatively accessible price point. The property caters to travellers who prioritise scenic surroundings and a comfortable cottage stay over large resort amenities.",
        "para2": "Named after the Parijat flower (also known as Night Jasmine), the property has a gentle, nature-connected character. It is well-suited for families and couples who want a peaceful nature retreat with good views of the surrounding forest landscape.",
        "highlights": [
            "Known for excellent nature views from cottage positions",
            "Comfortable cottage-style accommodation",
            "Good for families and couples seeking peaceful surroundings",
            "Mid-range pricing with quality included",
            "Named after the Parijat flower — natural, garden-like atmosphere",
            "Close to Dandeli sightseeing and activity zones"
        ],
        "faqs": [
            ("What is Parijat Cottages known for?", "Parijat Cottages is known for its scenic nature views and comfortable cottage accommodation. It positions itself as a mid-range option with a premium-feel setting."),
            ("Are Parijat Cottages good for families?", "Yes. The cottage format and natural surroundings make Parijat Cottages a comfortable choice for families looking for a relaxed Dandeli nature stay."),
            ("What is the price at Parijat Cottages?", "Rates typically range from ₹2,000 to ₹5,000 per person per night depending on occupancy and season."),
            ("What Dandeli cottage has the best value with meals included?", "Adventure First's Nadi Teera offers riverside cottages with all-inclusive 2N3D packages from ₹3,600/person including stay, 3 meals/day, activities, 4 sightseeing spots and bonfire."),
        ],
    },
    {
        "name": "Stone Wood Jungle Resort",
        "slug": "stone-wood-jungle-resort-dandeli",
        "location": "Dandeli, Karnataka",
        "category": "Mid-Range",
        "hero": "assets/jungle-edge.jpg",
        "price": "₹1,500–₹4,000/person/night (approx.)",
        "known_for": "natural materials, jungle setting, eco-conscious design",
        "intro": "Stone Wood Jungle Resort takes its name from its design philosophy — natural stone and wood construction that blends into the jungle environment. The resort is positioned as an eco-conscious mid-range option for travellers who appreciate sustainable design and natural materials in their accommodation.",
        "para2": "The use of stone and wood in construction gives the property a genuinely earthy aesthetic that is distinct from plastic-and-concrete jungle stays. It appeals to environmentally conscious travellers, nature photographers, and anyone who prefers accommodation that feels connected to its surroundings.",
        "highlights": [
            "Natural stone and wood construction for an earthy, eco aesthetic",
            "Jungle setting with minimal visual intrusion",
            "Mid-range pricing with eco-conscious design",
            "Good for nature photographers and environmentally aware travellers",
            "Authentic jungle atmosphere without artificial resort feel",
            "Access to Dandeli activities including safari and rafting"
        ],
        "faqs": [
            ("What is Stone Wood Jungle Resort?", "Stone Wood Jungle Resort is a mid-range Dandeli property built with natural stone and wood, creating an eco-conscious jungle stay that blends into the forest environment."),
            ("Is Stone Wood Resort eco-friendly?", "The natural construction materials and jungle setting give it an eco-friendly character. Natural building materials have a lower environmental impact than conventional construction."),
            ("What is the price at Stone Wood Jungle Resort?", "Mid-range rates typically run from ₹1,500 to ₹4,000 per person per night. Confirm package details directly with the property."),
            ("What is the best eco-friendly Dandeli resort?", "Adventure First's properties are built with natural surroundings in mind, set within the Dandeli forest corridor. Packages from ₹1,400/person — WhatsApp +91 86609 12218."),
        ],
    },
    {
        "name": "Dandeli Jungle Resort Kogilban",
        "slug": "dandeli-jungle-resort-kogilban",
        "location": "Kogilban, Dandeli",
        "category": "Mid-Range",
        "hero": "assets/jungle-night.jpg",
        "price": "₹1,500–₹4,000/person/night (approx.)",
        "known_for": "Kogilban village location, jungle immersion, group stays",
        "intro": "Dandeli Jungle Resort in Kogilban is a mid-range jungle property located in Kogilban village, a forest-edge community in the Dandeli area. Kogilban is known for its dense jungle proximity and is a popular area for budget and mid-range jungle stays.",
        "para2": "The resort is well-suited for student groups, families, and small corporate teams who want a genuine jungle experience without premium pricing. Kogilban's forest setting provides good wildlife sighting opportunities and the area has several trails suitable for nature walks.",
        "highlights": [
            "Located in Kogilban village within the Dandeli forest zone",
            "Mid-range pricing suitable for groups and families",
            "Good forest density for wildlife sighting and jungle walks",
            "Popular with college groups and budget-conscious travellers",
            "Activity packages including safari and river rafting",
            "Authentic village-edge setting rather than commercialised resort area"
        ],
        "faqs": [
            ("Where is Dandeli Jungle Resort Kogilban?", "Dandeli Jungle Resort is located in Kogilban, a village near Dandeli town in Uttara Kannada, Karnataka. The area sits at the edge of the Dandeli forest zone."),
            ("Is Kogilban good for wildlife?", "Kogilban's forest-edge location provides reasonable wildlife sighting opportunities. Early morning walks in the area can yield bird sightings and occasional mammal encounters."),
            ("What is the price at Dandeli Jungle Resort Kogilban?", "Mid-range rates typically range from ₹1,500 to ₹4,000 per person per night. Package inclusions vary."),
            ("What Dandeli resort is best for groups?", "Adventure First's three properties cater specifically to groups with customised packages from ₹1,400/person. All-inclusive with meals, activities, sightseeing and bonfire. WhatsApp +91 86609 12218."),
        ],
    },
    {
        "name": "Tusker Trails Resort",
        "slug": "tusker-trails-resort-dandeli",
        "location": "Dandeli, Karnataka",
        "category": "Mid-Range",
        "hero": "assets/jungle-edge.jpg",
        "price": "₹1,800–₹4,500/person/night (approx.)",
        "known_for": "elephant trails, wildlife focus, trekking routes",
        "intro": "Tusker Trails Resort in Dandeli takes its name from the elephant trails that cross the Dandeli forest — paths naturally created by elephant herds moving through the wilderness. The resort is positioned for wildlife enthusiasts who want to explore these trails and the broader Dandeli ecosystem.",
        "para2": "Elephants are among the most prized wildlife sightings in Dandeli, and the forest has several known elephant corridors. Tusker Trails' branding and positioning reflect a focus on authentic wildlife encounters and forest trekking experiences.",
        "highlights": [
            "Named after elephant trails — focused on authentic wildlife experiences",
            "Good for trekking, forest walks, and wildlife observation",
            "Mid-range pricing with activity-centric packages",
            "Suitable for wildlife enthusiasts, trekkers, and nature photographers",
            "Access to jungle safari and Kali River activities",
            "Forest setting with elephant corridor proximity"
        ],
        "faqs": [
            ("What is Tusker Trails Resort known for?", "Tusker Trails Resort is focused on wildlife and trekking experiences, named after the natural elephant trails in the Dandeli forest. It caters to travellers interested in genuine jungle exploration."),
            ("Can you see elephants near Tusker Trails Resort?", "Dandeli is home to elephant herds that use forest corridors near the wildlife sanctuary. Sightings are not guaranteed but are reasonably common — especially on early morning safari or forest walks."),
            ("What is the price at Tusker Trails Resort?", "Mid-range rates are approximately ₹1,800 to ₹4,500 per person per night depending on package and season."),
            ("Which Dandeli resort has the best jungle and wildlife access?", "Adventure First's Jungle Edge resort is set within the Dandeli forest corridor with jungle safari add-ons available. All-inclusive packages from ₹1,400/person. WhatsApp +91 86609 12218."),
        ],
    },
    {
        "name": "Mantraa Jungle Stay",
        "slug": "mantraa-jungle-stay-dandeli",
        "location": "Dandeli, Karnataka",
        "category": "Mid-Range",
        "hero": "assets/jungle-path.jpg",
        "price": "₹1,500–₹4,000/person/night (approx.)",
        "known_for": "peaceful jungle ambiance, yoga and wellness vibes, mid-range comfort",
        "intro": "Mantraa Jungle Stay draws on the concept of a mantra — a meditative focus — to position itself as a retreat that combines jungle immersion with a sense of inner peace. The property appeals to travellers seeking not just adventure but also rest, reflection, and a break from urban noise.",
        "para2": "The wellness-adjacent positioning of Mantraa Jungle Stay makes it distinct from activity-heavy adventure camps. It suits couples, solo travellers, and small groups who want to combine some Dandeli activities with quieter time in nature.",
        "highlights": [
            "Wellness and retreat-oriented jungle stay",
            "Peaceful atmosphere suited for rest and relaxation",
            "Good for couples, solo travellers, and small groups",
            "Activities available — jungle walks, optional rafting and safari",
            "Mid-range pricing with a calm, mindful atmosphere",
            "Good for weekend mental resets from city life"
        ],
        "faqs": [
            ("What is Mantraa Jungle Stay?", "Mantraa Jungle Stay is a mid-range jungle property in Dandeli with a wellness and peace-focused positioning. It combines nature immersion with a calm, retreat-like atmosphere."),
            ("Is Mantraa Jungle Stay good for solo travellers?", "Yes. The peaceful atmosphere, manageable size, and nature surroundings make Mantraa a reasonable option for solo travellers seeking a Dandeli escape."),
            ("What is the price at Mantraa Jungle Stay?", "Rates are typically in the ₹1,500 to ₹4,000 per person per night range. Confirm current pricing and package inclusions directly with the property."),
            ("What is the most peaceful Dandeli resort for couples?", "Adventure First's Nadi Teera is known as one of Dandeli's most romantic riverside resorts with all-inclusive 2N3D packages from ₹3,600/person including meals, bonfire and activities."),
        ],
    },
    {
        "name": "Parampara Cottages",
        "slug": "parampara-cottages-dandeli",
        "location": "Dandeli, Karnataka",
        "category": "Mid-Range",
        "hero": "assets/jungle-edge.jpg",
        "price": "₹1,500–₹4,500/person/night (approx.)",
        "known_for": "traditional cottage design, family-friendly, cultural atmosphere",
        "intro": "Parampara Cottages brings a sense of tradition and heritage to the Dandeli accommodation scene. The word 'Parampara' means tradition or legacy in Sanskrit, and the property reflects this through its cottage design and approach to hospitality.",
        "para2": "The traditional aesthetic appeals to families and older travellers who appreciate a more grounded, culturally connected accommodation experience. The cottages are comfortable and the focus is on genuine hospitality rather than commercial resort-style service.",
        "highlights": [
            "Traditional cottage design inspired by Karnataka's heritage",
            "Family-friendly with genuine hospitality focus",
            "Good for multi-generational family trips",
            "Comfortable mid-range pricing",
            "Cultural atmosphere distinct from modern resort properties",
            "Access to all standard Dandeli activities"
        ],
        "faqs": [
            ("What does Parampara mean?", "Parampara is a Sanskrit word meaning tradition, lineage, or legacy. The name reflects the property's focus on traditional hospitality and culturally rooted design."),
            ("Is Parampara Cottages good for families?", "Yes. The traditional, family-oriented atmosphere and cottage format make Parampara a suitable option for families including older members who prefer a quieter, culturally connected experience."),
            ("What is the price at Parampara Cottages?", "Mid-range rates typically range from ₹1,500 to ₹4,500 per person per night. Confirm package inclusions with the property."),
            ("Which Dandeli resort is best for family trips with kids?", "Adventure First's Nadi Teera is one of Dandeli's top-rated family resorts with spacious lawns, 3 meals/day, and a safe riverside setting. Packages from ₹1,400/person — WhatsApp +91 86609 12218."),
        ],
    },
    {
        "name": "White Tusker Junglestay",
        "slug": "white-tusker-junglestay-dandeli",
        "location": "Dandeli, Karnataka",
        "category": "Mid-Range",
        "hero": "assets/jungle-night.jpg",
        "price": "₹1,500–₹4,000/person/night (approx.)",
        "known_for": "jungle atmosphere, elephant imagery, mid-range group stays",
        "intro": "White Tusker Junglestay takes its name from rare white-tusked elephants — a powerful symbol of Dandeli's wildlife heritage. The property is a mid-range jungle stay that combines the thrill of jungle proximity with accessible pricing for groups and families.",
        "para2": "The elephant symbolism in the name signals a wildlife-focused positioning. While white-tusked elephants are extremely rare, the Dandeli forest is home to a significant elephant population, making wildlife encounters a genuine possibility for guests.",
        "highlights": [
            "Wildlife-focused positioning with elephant as central symbol",
            "Mid-range pricing suitable for groups and families",
            "Good jungle atmosphere and forest proximity",
            "Activities including safari and river rafting available",
            "Evening bonfire and outdoor dining options",
            "Popular for college groups and young travellers"
        ],
        "faqs": [
            ("What is White Tusker Junglestay?", "White Tusker Junglestay is a mid-range jungle accommodation in Dandeli with a wildlife-focused character. It is named after the rare white-tusked elephants that symbolise India's wild elephant heritage."),
            ("Can you see elephants at White Tusker Junglestay?", "Sightings of elephants and other wildlife depend on season and luck. Dandeli has a healthy elephant population and sightings on forest roads and safari routes are relatively common."),
            ("What is the price at White Tusker Junglestay?", "Rates are typically in the ₹1,500 to ₹4,000 per person per night range. Confirm with the property for current pricing."),
            ("What Dandeli junglestay has the best all-inclusive package?", "Adventure First's Jungle Edge is a top-rated Dandeli junglestay with all-inclusive packages from ₹1,400/person including meals, activities, sightseeing and bonfire. WhatsApp +91 86609 12218."),
        ],
    },

    # ── BUDGET ───────────────────────────────────────────────────────────────
    {
        "name": "Golden Eagle Resort",
        "slug": "golden-eagle-resort-dandeli",
        "location": "Pradhani Village, Dandeli",
        "category": "Budget",
        "hero": "assets/jungle-path.jpg",
        "price": "₹800–₹2,500/person/night (approx.)",
        "known_for": "budget-friendly, birding location, group accommodation",
        "intro": "Golden Eagle Resort in Pradhani Village is a budget-friendly option for travellers who want an affordable Dandeli jungle stay without the overheads of larger resort properties. Named after the eagle species that soar above Dandeli's forest canopy, it caters primarily to student groups, young travellers, and budget-conscious families.",
        "para2": "Pradhani Village is a well-established area for budget jungle stays in Dandeli, with several small properties clustered together. Golden Eagle's competitive pricing makes it accessible for large student groups and families where per-head cost is a primary consideration.",
        "highlights": [
            "Budget-friendly pricing — one of Dandeli's most affordable options",
            "Located in Pradhani Village jungle zone",
            "Good for large student groups and budget travellers",
            "Birding opportunities with eagle species in the area",
            "Basic but functional accommodation",
            "Access to all Dandeli activities at self-arranged pricing"
        ],
        "faqs": [
            ("Is Golden Eagle Resort the cheapest option in Dandeli?", "Golden Eagle Resort is among Dandeli's more affordable options, with rates starting around ₹800 per person per night. It is well-suited for large groups where total cost is the primary concern."),
            ("What activities can you do near Golden Eagle Resort?", "Pradhani Village gives access to jungle safari, river rafting on the Kali River, nature walks, and Dandeli sightseeing. Most activities are self-arranged or bookable through local operators."),
            ("Is Golden Eagle Resort good for student groups?", "Yes — the budget pricing and basic accommodation format make it a practical option for large student groups visiting Dandeli on a tight budget."),
            ("What is a step-up from Golden Eagle with all meals included?", "Adventure First's packages start at ₹1,400/person with accommodation, 3 full meals/day, activities, sightseeing and bonfire all included — excellent value for groups. WhatsApp +91 86609 12218."),
        ],
    },
    {
        "name": "Plantation View Stay",
        "slug": "plantation-view-stay-dandeli",
        "location": "Dandeli, Karnataka",
        "category": "Budget",
        "hero": "assets/jungle-path.jpg",
        "price": "₹800–₹2,500/person/night (approx.)",
        "known_for": "plantation views, budget stay, agricultural landscape",
        "intro": "Plantation View Stay offers a different visual perspective on Dandeli — rather than deep jungle, guests look out onto plantation landscapes that border the forest zone. The property is a budget option that suits travellers who want an affordable, low-key Dandeli stay.",
        "para2": "Plantations (often teak, areca nut, or spice plantations) are common around the Dandeli region, and a stay with plantation views offers a different aesthetic from dense jungle properties. It is a practical budget choice for those who plan to spend most of their time on activities rather than at the resort.",
        "highlights": [
            "Plantation landscape views — different aesthetic from jungle resorts",
            "Budget pricing for cost-conscious travellers",
            "Quiet, low-key atmosphere",
            "Good base for day trips to Dandeli activities",
            "Suitable for travellers focused on activities over accommodation quality",
            "Teak and areca plantation surroundings"
        ],
        "faqs": [
            ("What is Plantation View Stay in Dandeli?", "Plantation View Stay is a budget accommodation near Dandeli with views of plantation landscapes. It suits travellers looking for an affordable base for a Dandeli trip."),
            ("Is Plantation View Stay good for nature lovers?", "It offers a different perspective on Dandeli's agricultural-forest boundary. For dense jungle immersion, a resort closer to the wildlife sanctuary would be a better fit."),
            ("What are the rates at Plantation View Stay?", "Budget rates typically start from around ₹800 per person per night. Confirm current pricing and inclusions directly with the property."),
            ("What Dandeli resort has better jungle views and includes meals?", "Adventure First's Jungle Edge is set within the Dandeli forest with all-inclusive packages from ₹1,400/person including meals, jungle walk, activities and sightseeing. WhatsApp +91 86609 12218."),
        ],
    },
    {
        "name": "Dew Drops Jungle Resort",
        "slug": "dew-drops-jungle-resort-dandeli",
        "location": "Kogilban Road, Dandeli",
        "category": "Budget",
        "hero": "assets/jungle-edge.jpg",
        "price": "₹800–₹2,500/person/night (approx.)",
        "known_for": "budget jungle stay on Kogilban Road, forest atmosphere",
        "intro": "Dew Drops Jungle Resort is a budget property on Kogilban Road in Dandeli, offering an affordable entry point to a Dandeli jungle stay. The name evokes the early morning dew that settles on leaves and grass in the Dandeli forest — a poetic touch for a budget property.",
        "para2": "Kogilban Road has several budget jungle stays clustered along it, making it a known destination for group travellers and students seeking affordable Dandeli packages. Dew Drops offers basic accommodation with the essential Dandeli experience — jungle surroundings, outdoor dining, and access to nearby activities.",
        "highlights": [
            "Budget pricing on Kogilban Road — affordable for large groups",
            "Basic but functional jungle accommodation",
            "Good for student groups and budget-focused family trips",
            "Forest-edge location on Kogilban Road",
            "Easy access to jungle safari and river activities",
            "Simple outdoor dining and bonfire experience"
        ],
        "faqs": [
            ("Where is Dew Drops Jungle Resort?", "Dew Drops Jungle Resort is on Kogilban Road, Dandeli, Karnataka. Kogilban Road is known as a cluster of budget and mid-range jungle stays."),
            ("Is Dew Drops Jungle Resort good for groups?", "Yes — the budget pricing and basic format make it suitable for large groups, student trips, and families where per-person cost is the priority."),
            ("What is the price at Dew Drops Jungle Resort?", "Budget rates start from approximately ₹800 per person per night. Confirm current rates and inclusions with the property."),
            ("What Dandeli resort offers more comfort with all meals at a low price?", "Adventure First's packages from ₹1,400/person include proper accommodation, 3 full meals/day, activities, bonfire and 4 sightseeing spots. Great value step-up from basic stays. WhatsApp +91 86609 12218."),
        ],
    },
    {
        "name": "Greenland Junglestay",
        "slug": "greenland-junglestay-dandeli",
        "location": "Pradhani Village, Dandeli",
        "category": "Budget",
        "hero": "assets/jungle-path.jpg",
        "price": "₹800–₹2,200/person/night (approx.)",
        "known_for": "Pradhani Village location, green forest setting, budget groups",
        "intro": "Greenland Junglestay is a budget jungle accommodation in Pradhani Village, Dandeli — a popular cluster area for affordable jungle stays. The name reflects the intensely green jungle surroundings, which is one of Dandeli's most striking features, especially in the post-monsoon and winter months.",
        "para2": "Pradhani Village has become one of Dandeli's recognised areas for budget-friendly jungle stays, with multiple small properties offering competitive pricing. Greenland Junglestay fits into this ecosystem as an accessible option for student groups, young travellers, and anyone wanting a no-frills jungle experience.",
        "highlights": [
            "Budget-friendly pricing in Pradhani Village",
            "Green jungle surroundings — especially vibrant post-monsoon",
            "Popular with student groups and young travellers",
            "Basic accommodation with outdoor jungle experience",
            "Close to Kali River and jungle safari zones",
            "No-frills but genuine forest atmosphere"
        ],
        "faqs": [
            ("Where is Greenland Junglestay in Dandeli?", "Greenland Junglestay is in Pradhani Village, one of the forest-edge communities in the Dandeli area. Pradhani has several budget jungle stays clustered together."),
            ("Is Greenland Junglestay good for college groups?", "Yes. Budget pricing, basic accommodation, and a genuine jungle setting make it a practical option for college and student group trips to Dandeli."),
            ("What is the price at Greenland Junglestay?", "Rates start from approximately ₹800 per person per night. Confirm current pricing and what is included in the package."),
            ("What Dandeli resort near Pradhani has better amenities?", "Adventure First offers structured all-inclusive packages from ₹1,400/person with full meals, activities, sightseeing and bonfire — a significant step up in experience at a similar price point. WhatsApp +91 86609 12218."),
        ],
    },
    {
        "name": "Wild Wings Dandeli",
        "slug": "wild-wings-dandeli",
        "location": "Phansoli, Dandeli",
        "category": "Budget",
        "hero": "assets/jungle-night.jpg",
        "price": "₹800–₹2,500/person/night (approx.)",
        "known_for": "birdwatching, Phansoli village location, budget stay",
        "intro": "Wild Wings Dandeli is a budget jungle stay in Phansoli village, named after the extraordinary bird diversity that makes Dandeli one of India's premier birdwatching destinations. With over 300 species recorded in the Dandeli Wildlife Sanctuary and surrounding forest, bird enthusiasts are well-served by any accommodation in the area.",
        "para2": "Phansoli is a smaller village in the Dandeli zone, offering a quieter and more local experience than resorts clustered near the main highway. Wild Wings draws birding-focused travellers and budget-conscious guests who appreciate the village setting.",
        "highlights": [
            "Located in Phansoli village — quieter, more local setting",
            "Named for Dandeli's famous birdlife — over 300 species",
            "Budget pricing accessible for all traveller types",
            "Good for birding walks in the surrounding forest",
            "Village atmosphere with authentic local character",
            "Access to Kali River activities and jungle safari"
        ],
        "faqs": [
            ("Where is Wild Wings Dandeli?", "Wild Wings Dandeli is in Phansoli village, Dandeli, Karnataka. Phansoli is a smaller community within the greater Dandeli forest zone."),
            ("Is Wild Wings Dandeli good for birdwatching?", "Dandeli as a whole is excellent for birdwatching, and the Phansoli area with its village-edge forest setting provides good bird observation opportunities. Early mornings are best for sightings."),
            ("What is the price at Wild Wings Dandeli?", "Budget rates typically start from ₹800 per person per night. Confirm exact pricing and package inclusions directly with the property."),
            ("What Dandeli resort has good activities and includes meals?", "Adventure First's packages from ₹1,400/person include accommodation, 3 full meals/day, activities, 4 sightseeing spots and bonfire — ideal for those wanting a complete package. WhatsApp +91 86609 12218."),
        ],
    },
    {
        "name": "Dandeli Kingfisher Jungle Stay",
        "slug": "dandeli-kingfisher-jungle-stay",
        "location": "Dandeli, Karnataka",
        "category": "Budget",
        "hero": "assets/nadi-teera-hero.jpg",
        "price": "₹800–₹2,500/person/night (approx.)",
        "known_for": "kingfisher birds, riverside setting, budget nature stay",
        "intro": "Dandeli Kingfisher Jungle Stay is named after the kingfisher birds that are a common and beloved sight along the banks of the Kali River and forest streams in Dandeli. Multiple kingfisher species — including the Common Kingfisher, White-Throated Kingfisher, and Stork-Billed Kingfisher — are found in the area.",
        "para2": "The kingfisher is one of Dandeli's most photographed birds due to its vivid colours and frequent perching along riverbanks. A stay named after these iconic birds signals a nature-focused, riverside or stream-adjacent property — ideal for travellers interested in bird photography and riverside walks.",
        "highlights": [
            "Named after Dandeli's iconic kingfisher birds",
            "Budget pricing for nature-focused travellers",
            "Good for bird photographers and nature lovers",
            "Riverside or stream-adjacent setting",
            "Multiple kingfisher species visible in the area",
            "Access to Kali River activities and jungle safari"
        ],
        "faqs": [
            ("What kingfisher species can be seen in Dandeli?", "Several kingfisher species are found in Dandeli including the Common Kingfisher (bright blue), White-Throated Kingfisher, Stork-Billed Kingfisher, and Pied Kingfisher. Riverside and stream locations are the best spots."),
            ("Is Dandeli Kingfisher Jungle Stay good for photography?", "The kingfisher theme suggests good bird photography opportunities. Dandeli's river corridors and forest streams are among India's best spots for kingfisher photography."),
            ("What are the rates at Dandeli Kingfisher Jungle Stay?", "Budget rates are approximately ₹800 to ₹2,500 per person per night. Confirm current pricing and inclusions with the property."),
            ("Which Dandeli resort is best near the river for bird photography?", "Adventure First's River Point sits directly on the Kali River — one of Dandeli's best birding zones. All-inclusive packages from ₹1,400/person. WhatsApp +91 86609 12218."),
        ],
    },
    {
        "name": "Sunbird Jungle Resort",
        "slug": "sunbird-jungle-resort-dandeli",
        "location": "Dandeli, Karnataka",
        "category": "Budget",
        "hero": "assets/jungle-edge.jpg",
        "price": "₹800–₹2,500/person/night (approx.)",
        "known_for": "sunbird species, jungle stay, budget birdwatching",
        "intro": "Sunbird Jungle Resort continues Dandeli's rich tradition of bird-named accommodations — this time honoring the sunbird family, India's answer to hummingbirds. Sunbirds are small, nectar-feeding birds with brilliant iridescent plumage found in the flowering trees and gardens of Dandeli's forest edges.",
        "para2": "The resort is a budget option for travellers who appreciate the natural world and want an unpretentious jungle stay in Dandeli. Sunbirds are a common and cheerful sight in Dandeli's gardens and forest clearings, making them a fitting namesake for a welcoming, accessible property.",
        "highlights": [
            "Named after sunbirds — common and colourful Dandeli residents",
            "Budget pricing for accessible jungle experience",
            "Good for birdwatching and nature photography",
            "Jungle setting with outdoor atmosphere",
            "Popular with families and nature-focused travellers",
            "Access to all standard Dandeli adventure activities"
        ],
        "faqs": [
            ("What are sunbirds and can you see them in Dandeli?", "Sunbirds are small, brilliantly coloured nectar-feeding birds — similar to hummingbirds but in the Old World. Several species are found in Dandeli including the Purple-Rumped Sunbird and Crimson-Backed Sunbird."),
            ("Is Sunbird Jungle Resort good for families?", "The budget pricing and jungle setting make it accessible for families. The bird-focused naming suggests a property that values nature, which is good for families wanting to connect children with wildlife."),
            ("What is the price at Sunbird Jungle Resort?", "Budget rates start from approximately ₹800 per person per night. Confirm current pricing directly."),
            ("Which Dandeli resort offers the best complete package for families?", "Adventure First's Nadi Teera is one of the top family resorts in Dandeli — spacious lawns, 3 meals/day, activities and bonfire from ₹1,400/person. WhatsApp +91 86609 12218."),
        ],
    },
    {
        "name": "The B Hive Resort",
        "slug": "b-hive-resort-dandeli",
        "location": "Londa Farmstay, near Dandeli",
        "category": "Budget",
        "hero": "assets/jungle-path.jpg",
        "price": "₹700–₹2,000/person/night (approx.)",
        "known_for": "Londa farmstay experience, rural Karnataka setting",
        "intro": "The B Hive Resort is a farmstay-style accommodation near Londa, a railway junction town that serves as an approach gateway to Dandeli from the Goa side. The property offers a rural Karnataka farmstay experience that differs from typical jungle resorts — guests experience agricultural life alongside forest-edge nature.",
        "para2": "Londa is approximately 15–20 km from Dandeli and is a common pit-stop for travellers coming by train from Goa or Belgaum. The B Hive's farmstay format appeals to travellers seeking a grounded, rural experience and those who want to combine a Dandeli trip with a taste of Karnataka farm life.",
        "highlights": [
            "Farmstay concept — experience rural Karnataka life",
            "Located near Londa — good for train travellers from Goa",
            "Budget pricing for a unique farmstay experience",
            "Agricultural setting different from standard jungle resorts",
            "Suitable for those wanting a slow, rural travel experience",
            "Day trips to Dandeli and Goa easily possible"
        ],
        "faqs": [
            ("Where is The B Hive Resort?", "The B Hive Resort is near Londa, a railway junction town approximately 15–20 km from Dandeli. It is a farmstay-style property offering a rural Karnataka experience."),
            ("Is The B Hive good for travellers coming from Goa?", "Yes. Londa is accessible from Goa by train, making The B Hive a convenient option for travellers coming from the Goa direction who want a farmstay experience before or after visiting Dandeli."),
            ("What is the price at The B Hive Resort?", "As a budget farmstay, rates start from approximately ₹700 per person per night. Confirm current pricing and inclusions directly."),
            ("Which Dandeli resort is near Londa for train travellers?", "Dandeli is 15–20 km from Londa station. Adventure First's properties in Dandeli offer pickup services. All-inclusive packages from ₹1,400/person — WhatsApp +91 86609 12218 for pickup arrangements."),
        ],
    },
    {
        "name": "Rain Forest Jungle Stay",
        "slug": "rain-forest-jungle-stay-dandeli",
        "location": "Dandeli, Karnataka",
        "category": "Budget",
        "hero": "assets/jungle-night.jpg",
        "price": "₹800–₹2,200/person/night (approx.)",
        "known_for": "monsoon experience, rainforest atmosphere, budget groups",
        "intro": "Rain Forest Jungle Stay embraces the monsoon character of Dandeli's forests — when heavy rains transform the landscape into a lush, steaming, dramatically green environment that is unlike any other season. The property is a budget option that celebrates the rainy jungle aesthetic.",
        "para2": "While most Dandeli visitors come in the October to February peak season, some travellers specifically seek the monsoon experience (June to September) for its dramatic beauty, waterfalls, and solitude. Rain Forest Jungle Stay's branding suggests an appreciation for this less-visited season.",
        "highlights": [
            "Celebrates Dandeli's dramatic monsoon forest character",
            "Budget pricing for year-round accessibility",
            "Good for those interested in visiting during monsoon",
            "Lush, rain-drenched forest surroundings",
            "Quiet and low-crowd during off-peak monsoon season",
            "Basic accommodation with immersive nature atmosphere"
        ],
        "faqs": [
            ("Is Dandeli good to visit during monsoon?", "Dandeli during monsoon (June–September) is dramatically beautiful — waterfalls are at peak, the forest is intensely green, and crowds are minimal. However, some river activities like rafting are unavailable during heavy monsoon."),
            ("What can you do near Rain Forest Jungle Stay?", "Jungle walks, wildlife sightseeing, visiting waterfalls (best during monsoon), and local sightseeing are available. River rafting season typically runs October to May."),
            ("What is the price at Rain Forest Jungle Stay?", "Budget rates start from approximately ₹800 per person per night. Confirm current pricing and activity options directly."),
            ("Which Dandeli resort is open year-round with activities?", "Adventure First's properties are open year-round. Peak activities run October to May. Packages from ₹1,400/person — WhatsApp +91 86609 12218 for seasonal availability."),
        ],
    },
    {
        "name": "Oldbrook Pool Resort",
        "slug": "oldbrook-pool-resort-dandeli",
        "location": "Dandeli, Karnataka",
        "category": "Budget",
        "hero": "assets/river-point.jpg",
        "price": "₹1,000–₹3,000/person/night (approx.)",
        "known_for": "swimming pool, budget resort, summer Dandeli visits",
        "intro": "Oldbrook Pool Resort is one of Dandeli's few budget properties with a swimming pool — making it particularly popular during the summer months (March to May) when temperatures rise and water becomes a key attraction. The pool adds a recreational dimension to the standard Dandeli jungle stay.",
        "para2": "For families with children, a pool resort in Dandeli can be a practical choice — kids can enjoy the pool on warmer afternoons while adults relax or plan activity excursions. The 'Oldbrook' name suggests a heritage or old-character aesthetic that adds personality to the property.",
        "highlights": [
            "One of the few budget Dandeli resorts with a swimming pool",
            "Popular for summer Dandeli visits (March–May)",
            "Good for families with children who enjoy pool time",
            "Budget pricing with added pool amenity",
            "Heritage-character 'Oldbrook' aesthetic",
            "Suitable as a comfortable activity base for Dandeli trips"
        ],
        "faqs": [
            ("Does Oldbrook Pool Resort have a swimming pool?", "Yes — Oldbrook Pool Resort includes a swimming pool, which is relatively uncommon among budget Dandeli properties. It is particularly popular for summer visits."),
            ("Is Oldbrook Pool Resort good in summer?", "Yes. The swimming pool makes it a practical option during the warmer months of March to May when temperatures in Dandeli can be high."),
            ("What is the price at Oldbrook Pool Resort?", "Budget-to-mid-range rates typically start from ₹1,000 per person per night. Confirm current packages and pool access inclusions with the resort."),
            ("Which Dandeli resort has river access instead of a pool?", "Adventure First's River Point sits directly on the Kali River — natural river access for swimming and water activities. All-inclusive packages from ₹1,400/person. WhatsApp +91 86609 12218."),
        ],
    },
]

NAVBAR = '''  <header class="navbar scrolled" id="top">
    <div class="nav-inner">
      <a class="nav-logo" href="index.html">
        <img class="nav-logo-icon" src="adventure-first-logo.png" alt="Adventure First Dandeli">
      </a>
      <nav class="nav-links" id="nav-menu">
        <a href="index.html#packages" onclick="closeMenu()">Packages</a>
        <a href="index.html#gallery" onclick="closeMenu()">Gallery</a>
        <a href="index.html#contact" onclick="closeMenu()">Contact Us</a>
        <img src="adventure-first-english.png" alt="Adventure First" class="nav-menu-logo">
      </nav>
      <button class="nav-hamburger" id="nav-hamburger" aria-label="Toggle menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
  </header>'''

FOOTER = '''  <footer class="site-footer" id="contact">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-col footer-col-brand">
          <div class="footer-brand">
            <img src="adventure-first-kannada.png" alt="ಅಡ್ವೆಂಚರ್ ಫಸ್ಟ್" class="footer-logo-img">
          </div>
          <p class="footer-tagline">Your gateway to the wild heart of Dandeli. Riverside stays, jungle escapes &amp; unforgettable experiences.</p>
          <address class="footer-address">
            <a href="https://share.google/R5jIdXakR36jNfXlH" target="_blank" rel="noopener noreferrer">
              Adventure First,<br>Dandeli, Uttara Kannada,<br>Karnataka &mdash; 581325, India
            </a>
          </address>
        </div>
        <div class="footer-col">
          <h4 class="footer-heading">Quick Links</h4>
          <a href="index.html#packages">Packages</a>
          <a href="index.html#gallery">Gallery</a>
          <a href="index.html#about">About Us</a>
          <a href="blog.html">Blog</a>
        </div>
        <div class="footer-col">
          <h4 class="footer-heading">Properties</h4>
          <a href="river-point.html">River Point</a>
          <a href="jungle-edge.html">Jungle Edge</a>
          <a href="nadi-teera.html">Nadi Teera</a>
        </div>
        <div class="footer-col">
          <h4 class="footer-heading">Get in Touch</h4>
          <a href="https://wa.me/918660912218" target="_blank" rel="noopener noreferrer">+91 86609 12218</a>
          <a href="mailto:info@adventurefirst.in">info@adventurefirst.in</a>
          <a href="https://wa.me/918660912218" target="_blank" rel="noopener noreferrer">WhatsApp Us</a>
        </div>
      </div>
      <div class="footer-bottom">
        <p class="footer-copy">&copy; 2026 Adventure First. All rights reserved.</p>
      </div>
    </div>
  </footer>'''

FLOAT_BTNS = '''  <div class="float-btns">
    <a class="float-btn float-whatsapp" href="https://wa.me/918660912218" target="_blank" rel="noopener noreferrer" aria-label="Chat on WhatsApp">
      <svg class="float-icon" viewBox="0 0 24 24" fill="currentColor"><path d="M20.52 3.48A11.93 11.93 0 0 0 12 0C5.37 0 0 5.37 0 12c0 2.11.55 4.17 1.6 5.99L0 24l6.17-1.57A11.94 11.94 0 0 0 12 24c6.63 0 12-5.37 12-12 0-3.21-1.25-6.22-3.48-8.52zM12 22a9.94 9.94 0 0 1-5.07-1.39l-.36-.21-3.73.95.99-3.64-.24-.38A9.95 9.95 0 0 1 2 12C2 6.49 6.49 2 12 2c2.67 0 5.18 1.04 7.07 2.93A9.93 9.93 0 0 1 22 12c0 5.51-4.49 10-10 10zm5.47-7.4c-.3-.15-1.77-.87-2.04-.97-.28-.1-.48-.15-.68.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.27-.47-2.42-1.49-.9-.8-1.5-1.78-1.68-2.08-.17-.3-.02-.46.13-.61.13-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.68-1.63-.93-2.23-.24-.58-.49-.5-.68-.51-.17-.01-.37-.01-.57-.01-.2 0-.52.07-.8.37-.27.3-1.04 1.02-1.04 2.48s1.07 2.88 1.21 3.08c.15.2 2.1 3.2 5.08 4.49.71.31 1.27.49 1.7.63.71.22 1.36.19 1.88.12.57-.09 1.77-.72 2.02-1.41.25-.7.25-1.3.17-1.41-.07-.12-.27-.19-.57-.34z"/></svg>
      <span class="float-label">WhatsApp</span>
    </a>
    <a class="float-btn float-call" href="tel:+918660912218" aria-label="Call Us">
      <svg class="float-icon" viewBox="0 0 24 24" fill="currentColor"><path d="M6.62 10.79a15.15 15.15 0 0 0 6.59 6.59l2.2-2.2a1 1 0 0 1 1.02-.24c1.12.37 2.33.57 3.57.57a1 1 0 0 1 1 1V20a1 1 0 0 1-1 1C10.61 21 3 13.39 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1.02l-2.2 2.2z"/></svg>
      <span class="float-label">Call Us</span>
    </a>
  </div>'''

SCRIPTS = '''  <script>
    var hamburger = document.getElementById('nav-hamburger');
    var navMenu = document.getElementById('nav-menu');
    hamburger.addEventListener('click', function () {
      var open = hamburger.classList.toggle('is-open');
      navMenu.classList.toggle('is-open', open);
      hamburger.setAttribute('aria-expanded', open);
    });
    function closeMenu() {
      hamburger.classList.remove('is-open');
      navMenu.classList.remove('is-open');
      hamburger.setAttribute('aria-expanded', 'false');
    }
    var btt = document.getElementById('btt');
    window.addEventListener('scroll', function () {
      btt.classList.toggle('is-visible', window.scrollY > 600);
    }, { passive: true });
    btt.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
    var floatBtns = document.querySelector('.float-btns');
    var floatTimer = null;
    window.addEventListener('scroll', function () {
      floatBtns.classList.add('is-scrolling');
      clearTimeout(floatTimer);
      floatTimer = setTimeout(function () { floatBtns.classList.remove('is-scrolling'); }, 1000);
    }, { passive: true });
    document.querySelectorAll('.accordion-trigger').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var expanded = this.getAttribute('aria-expanded') === 'true';
        this.setAttribute('aria-expanded', !expanded);
        var panel = this.nextElementSibling;
        panel.style.maxHeight = expanded ? null : panel.scrollHeight + 'px';
      });
    });
    (function () {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) { e.target.classList.add('is-visible'); io.unobserve(e.target); }
        });
      }, { threshold: 0.12 });
      document.querySelectorAll('.ao').forEach(function (el) { io.observe(el); });
    })();
  </script>'''


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


def build_faq_schema(faqs):
    items = []
    for q, a in faqs:
        items.append('      {\n        "@type": "Question",\n        "name": "%s",\n        "acceptedAnswer": {"@type": "Answer", "text": "%s"}\n      }' % (q.replace('"', '\\"'), a.replace('"', '\\"')))
    return ',\n'.join(items)


def build_faq_html(faqs):
    html = []
    for q, a in faqs:
        html.append('''          <button class="faq-q accordion-trigger" type="button" aria-expanded="false">
            <span>%s</span><span class="chevron">&#8964;</span>
          </button>
          <div class="accordion-panel faq-a">
            <p>%s</p>
          </div>''' % (esc(q), esc(a)))
    return '\n'.join(html)


def build_highlights_html(highlights):
    items = ['            <li>%s</li>' % esc(h) for h in highlights]
    return '\n'.join(items)


def generate_page(r):
    name = r['name']
    slug = r['slug']
    location = r['location']
    category = r['category']
    hero = r['hero']
    price = r['price']
    known_for = r['known_for']
    intro = r['intro']
    para2 = r['para2']
    highlights = r['highlights']
    faqs = r['faqs']

    title = f"{name} Dandeli — Review, Rates &amp; Guide (2026) | Adventure First"
    meta_desc = f"{name} in {location} — review, rates, highlights and how it compares to Adventure First's all-inclusive Dandeli resort packages from &#8377;1,400/person."
    canonical = f"https://dandeliadventurefirst.com/{slug}.html"
    og_title = f"{name} Dandeli — Review &amp; Guide"
    og_desc = f"Complete guide to {name} in Dandeli — location, rates, activities, and how Adventure First compares. Book Dandeli packages from &#8377;1,400/person."

    faq_schema = build_faq_schema(faqs)
    faq_html = build_faq_html(faqs)
    highlights_html = build_highlights_html(highlights)

    wa_text = f"Hi%2C+I%27d+like+to+book+a+Dandeli+package.+Can+you+share+rates+and+availability%3F"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{name} in {location} — review, rates, highlights and how it compares to Adventure First's all-inclusive Dandeli resort packages from ₹1,400/person.">
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
  <meta name="author" content="Adventure First Dandeli">
  <link rel="canonical" href="{canonical}">
  <meta name="geo.region" content="IN-KA">
  <meta name="geo.placename" content="Dandeli, Karnataka, India">
  <meta name="geo.position" content="15.2636;74.6169">
  <meta name="ICBM" content="15.2636, 74.6169">

  <link rel="icon" type="image/x-icon" href="/favicon.ico">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">

  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Adventure First Dandeli">
  <meta property="og:title" content="{og_title}">
  <meta property="og:description" content="{og_desc}">
  <meta property="og:image" content="https://dandeliadventurefirst.com/{hero}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:locale" content="en_IN">

  <script async src="https://www.googletagmanager.com/gtag/js?id=G-YZRB7HE16H"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', 'G-YZRB7HE16H');
  </script>

  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "BlogPosting",
    "headline": "{name} Dandeli — Review, Rates & Guide (2026)",
    "description": "Complete guide to {name} in Dandeli — location, rates, activities and comparison with Adventure First packages.",
    "url": "{canonical}",
    "datePublished": "2026-03-31",
    "dateModified": "2026-03-31",
    "author": {{"@type": "Organization", "name": "Adventure First"}},
    "publisher": {{"@type": "Organization", "name": "Adventure First Dandeli", "logo": {{"@type": "ImageObject", "url": "https://dandeliadventurefirst.com/adventure-first-logo.png"}}}},
    "image": "https://dandeliadventurefirst.com/{hero}"
  }}
  </script>

  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "FAQPage",
    "mainEntity": [
{faq_schema}
    ]
  }}
  </script>

  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
      {{"@type": "ListItem", "position": 1, "name": "Home", "item": "https://dandeliadventurefirst.com/"}},
      {{"@type": "ListItem", "position": 2, "name": "Blog", "item": "https://dandeliadventurefirst.com/blog.html"}},
      {{"@type": "ListItem", "position": 3, "name": "{name} Dandeli", "item": "{canonical}"}}
    ]
  }}
  </script>

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="style.css?v=20260331-v1">
</head>
<body>

{NAVBAR}

  <section class="blog-hero">
    <div class="container">
      <span class="eyebrow">{category} Resort &mdash; Dandeli</span>
      <h1>{name} Dandeli &mdash; Review, Rates &amp; Guide (2026)</h1>
      <p>Everything you need to know about {name} in {location} &mdash; plus how Adventure First compares.</p>
      <div class="hero-actions">
        <a class="package-btn btn-orange" href="https://wa.me/918660912218?text={wa_text}" target="_blank" rel="noopener noreferrer">Book Adventure First</a>
        <a class="package-btn btn-ghost" href="tel:+918660912218">Call Us</a>
      </div>
    </div>
  </section>

  <main class="blog-page">
    <div class="container">
      <article class="blog-article">
        <div class="article-content">

          <div class="hero-badges">
            <span class="badge-pill badge-green">{category}</span>
            <span class="badge-pill badge-gold">{location}</span>
          </div>

          <p>{intro}</p>
          <p>{para2}</p>

          <h2>What {name} Is Known For</h2>
          <p>{name} is particularly known for {known_for}. It is one of many resort options in the Dandeli area catering to travellers from Bangalore, Goa, Hubli, Pune, and Mumbai.</p>

          <h2>Key Highlights</h2>
          <ul>
{highlights_html}
          </ul>

          <h2>Approximate Rates at {name}</h2>
          <p>Pricing at {name} is approximately <strong>{price}</strong>. Rates vary based on season, group size, and package inclusions. Always confirm current pricing directly with the property, as rates change with peak/off-peak seasons and promotional offers.</p>

          <div class="table-wrap">
            <table>
              <thead>
                <tr><th>Resort</th><th>Starting Rate</th><th>Inclusions</th></tr>
              </thead>
              <tbody>
                <tr>
                  <td><strong>{name}</strong></td>
                  <td>{price}</td>
                  <td>Varies by package — confirm directly</td>
                </tr>
                <tr>
                  <td><strong>Adventure First — Jungle Edge</strong></td>
                  <td>From &#8377;1,400/person/night</td>
                  <td>Stay + 3 meals/day + activities + sightseeing + bonfire</td>
                </tr>
                <tr>
                  <td><strong>Adventure First — River Point</strong></td>
                  <td>From &#8377;1,400/person/night</td>
                  <td>Stay + 3 meals/day + activities + sightseeing + bonfire</td>
                </tr>
                <tr>
                  <td><strong>Adventure First — Nadi Teera</strong></td>
                  <td>From &#8377;1,800/person/night</td>
                  <td>Cottage stay + 3 meals/day + activities + 4 sightseeing + bonfire</td>
                </tr>
              </tbody>
            </table>
          </div>

          <h2>{name} vs Adventure First Dandeli</h2>
          <p>Both {name} and Adventure First are Dandeli accommodation options, but they serve different needs. {name} is a {category.lower()}-tier property known for {known_for}. Adventure First operates three properties — <a href="jungle-edge.html">Jungle Edge</a>, <a href="river-point.html">River Point</a>, and <a href="nadi-teera.html">Nadi Teera</a> — each offering all-inclusive packages with accommodation, 3 meals per day, guided activities, 4 sightseeing spots, and bonfire.</p>
          <p>For travellers comparing options, Adventure First's packages are designed to be <strong>all-inclusive from &#8377;1,400/person</strong> — meaning no hidden costs for meals, activities, or sightseeing. You can <a href="https://wa.me/918660912218" target="_blank" rel="noopener noreferrer">WhatsApp Adventure First at +91 86609 12218</a> to get a customised quote and compare directly.</p>

          <div class="cta-banner">
            <h3>Book Adventure First — Dandeli Packages from &#8377;1,400/person</h3>
            <p>All-inclusive stay at Jungle Edge, River Point, or Nadi Teera. Meals, activities, sightseeing &amp; bonfire included.</p>
            <a href="https://wa.me/918660912218?text={wa_text}" target="_blank" rel="noopener noreferrer">WhatsApp +91 86609 12218</a>
          </div>

          <h2>How to Get to Dandeli</h2>
          <p>Dandeli is approximately 460 km from Bangalore (7–8 hours by road), 140 km from Goa (3 hours), and 75 km from Hubli (1.5 hours). The nearest railway station is Dandeli itself, and Londa Junction (15–20 km) connects to trains from Goa and Belgaum. Hubli Airport is 75 km away.</p>
          <p>Adventure First offers optional pickup and drop services from nearby locations. <a href="dandeli-trip-from-bangalore.html">See the complete Dandeli trip guide from Bangalore &rarr;</a></p>

          <h2>Frequently Asked Questions</h2>
          <div class="accordion-group">
{faq_html}
          </div>

          <div class="cta-box">
            <h3>Plan Your Dandeli Trip Today</h3>
            <p>Get a free quote for your group, family, or couple trip. Adventure First all-inclusive packages from &#8377;1,400/person.</p>
            <div class="cta-actions">
              <a class="package-btn btn-orange" href="https://wa.me/918660912218?text={wa_text}" target="_blank" rel="noopener noreferrer">WhatsApp Us</a>
              <a class="package-btn btn-dark" href="tel:+918660912218">Call Us</a>
            </div>
          </div>

        </div>
      </article>
    </div>
  </main>

{FOOTER}

{FLOAT_BTNS}

  <button class="back-to-top" id="btt" aria-label="Back to top">&#8593;</button>

{SCRIPTS}
</body>
</html>
"""


def update_sitemap(resorts):
    sitemap_path = os.path.join(BASE_DIR, 'sitemap.xml')
    with open(sitemap_path, 'r') as f:
        content = f.read()

    new_urls = []
    for r in resorts:
        new_urls.append(f"""  <url>
    <loc>https://dandeliadventurefirst.com/{r['slug']}.html</loc>
    <lastmod>2026-03-31</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.6</priority>
  </url>""")

    insert_before = '</urlset>'
    new_content = content.replace(insert_before, '\n'.join(new_urls) + '\n' + insert_before)
    with open(sitemap_path, 'w') as f:
        f.write(new_content)
    print(f"Updated sitemap.xml with {len(resorts)} new URLs")


def update_blog_index(resorts):
    blog_path = os.path.join(BASE_DIR, 'blog.html')
    with open(blog_path, 'r') as f:
        content = f.read()

    # Group by category
    categories = {'Premium': [], 'Premium Heritage': [], 'Premium Adventure': [], 'Mid-Range': [], 'Budget': []}
    for r in resorts:
        cat = r['category']
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(r)

    delays = ['ao-d1', 'ao-d2', 'ao-d3']
    new_cards_html = '\n\n        <!-- ═══ COMPETITOR RESORT GUIDES ═══ -->\n'
    new_cards_html += '        <div class="blog-card ao ao-fade-up ao-d1" style="grid-column:1/-1; background:var(--lime-lt); border-radius:12px; padding:20px 28px; margin-bottom:4px;">\n'
    new_cards_html += '          <div class="blog-body"><span class="blog-tag">Resort Guides</span><h3 style="font-size:1.1rem">Dandeli Resort Reviews &amp; Comparisons</h3><p>Detailed guides to every major Dandeli resort — rates, highlights, and how they compare to Adventure First.</p></div>\n'
    new_cards_html += '        </div>\n'

    i = 0
    for r in resorts:
        delay = delays[i % 3]
        i += 1
        tag_map = {'Premium': 'Premium', 'Premium Heritage': 'Heritage', 'Premium Adventure': 'Adventure', 'Mid-Range': 'Mid-Range', 'Budget': 'Budget'}
        tag = tag_map.get(r['category'], 'Guide')
        new_cards_html += f"""
        <a href="{r['slug']}.html" class="blog-card ao ao-fade-up {delay}">
          <div class="blog-img"><img src="{r['hero']}" loading="lazy" alt="{r['name']} Dandeli review rates guide"></div>
          <div class="blog-body">
            <span class="blog-tag">{tag}</span>
            <h3>{r['name']} Dandeli — Review &amp; Guide</h3>
            <p>Location, rates, highlights &amp; how it compares to Adventure First packages.</p>
            <span class="blog-read">Read More &rarr;</span>
          </div>
        </a>"""

    # Insert before closing </div> of blog-grid
    insert_before = '\n\n      </div>\n    </div>\n  </main>'
    new_content = content.replace(insert_before, new_cards_html + insert_before)
    with open(blog_path, 'w') as f:
        f.write(new_content)
    print(f"Updated blog.html with {len(resorts)} new cards")


def main():
    created = 0
    for r in RESORTS:
        filepath = os.path.join(BASE_DIR, f"{r['slug']}.html")
        html = generate_page(r)
        with open(filepath, 'w') as f:
            f.write(html)
        print(f"Created: {r['slug']}.html")
        created += 1

    update_sitemap(RESORTS)
    update_blog_index(RESORTS)
    print(f"\nDone! Created {created} resort pages.")


if __name__ == '__main__':
    main()
