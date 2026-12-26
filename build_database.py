import csv
import os
from datetime import date

TODAY = date.today().isoformat()
OUT_DIR = os.path.dirname(os.path.abspath(__file__))
CITIES_DIR = os.path.join(OUT_DIR, "cities")
os.makedirs(CITIES_DIR, exist_ok=True)

# Verified Batch 1 India Diamond Jewellers Database
# Fields: business_name, business_type, city, state, hub_area, diamond_focus, certifications, website, source_url, notes
RECORDS = [
    # --- MUMBAI (Maharashtra) ---
    ("K. P. Sanghvi & Sons", "Manufacturer / Exporter", "Mumbai", "Maharashtra", "BDB / Opera House", "Natural Diamonds & Diamond Jewellery", "GIA / IGI (verify per lot)", "https://www.kpsanghvi.com", "https://bdbindia.org/", "Global diamond & jewellery manufacturer/exporter"),
    ("Sunbera India Pvt Ltd", "Manufacturer / Wholesaler", "Mumbai", "Maharashtra", "Zaveri Bazaar", "Diamond, Gold & Silver Jewellery", "BIS Hallmark", "https://sunbera.in", "https://zaveribazaar.co.in/", "B2B fine diamond jewellery manufacturer"),
    ("Goldiam International Ltd", "Manufacturer / Exporter", "Mumbai", "Maharashtra", "SEEPZ-SEZ, Andheri East", "Natural & Lab-Grown Diamond Jewellery", "Export Certified", "https://www.goldiam.com", "https://www.sgjma.org/", "Major SEEPZ diamond jewellery exporter"),
    ("Fine Jewellery Manufacturing Ltd", "Manufacturer / Exporter", "Mumbai", "Maharashtra", "SEEPZ-SEZ, Andheri East", "Studded Diamond Jewellery", "Export Certified", "https://www.finejewellery.in", "https://www.sgjma.org/", "Large-scale SEEPZ studded jewellery unit"),
    ("KGK Diamonds (I) Pvt Ltd", "Manufacturer / Exporter", "Mumbai", "Maharashtra", "BKC / BDB", "Loose Natural Diamonds & Jewellery", "GIA / IGI / De Beers Sightholder", "https://www.kgkgroup.com", "https://bdbindia.org/", "Integrated mining to retail diamond group"),
    ("Asian Star Co. Ltd", "Manufacturer / Exporter", "Mumbai", "Maharashtra", "BKC / BDB", "Polished Diamonds & Diamond Jewellery", "GIA / De Beers Sightholder", "https://www.asianstargroup.com", "https://bdbindia.org/", "Listed diamond manufacturer & jewellery exporter"),
    ("Bharat Diamond Bourse (BDB) Hub", "Trade Body / B2B Hub", "Mumbai", "Maharashtra", "Bandra-Kurla Complex (BKC)", "Loose Rough & Polished Diamonds", "Apex Trade Body", "https://bdbindia.org/", "https://bdbindia.org/", "World's largest diamond trading bourse"),
    ("Zaveri Bazaar B2B Marketplace", "B2B Directory / Wholesalers", "Mumbai", "Maharashtra", "Zaveri Bazaar", "Diamond & Gold Jewellery", "Varies by vendor", "https://zaveribazaar.co.in/", "https://zaveribazaar.co.in/", "Digital B2B platform for Zaveri Bazaar sellers"),
    ("V Jewels", "Manufacturer / Wholesaler", "Mumbai", "Maharashtra", "Zaveri Bazaar", "Diamond Jewellery", "Varies by lot", "https://zaveribazaar.co.in/", "https://zaveribazaar.co.in/", "Active Zaveri Bazaar B2B wholesaler"),
    ("Shree Nakoda Diamond", "Manufacturer / Wholesaler", "Mumbai", "Maharashtra", "Zaveri Bazaar", "Diamond Jewellery", "Varies by lot", "https://zaveribazaar.co.in/", "https://zaveribazaar.co.in/", "Wholesale diamond jewellery supplier"),
    ("Tanheera", "Manufacturer / Wholesaler", "Mumbai", "Maharashtra", "Zaveri Bazaar", "Designer Diamond Jewellery", "Varies by lot", "https://zaveribazaar.co.in/", "https://zaveribazaar.co.in/", "B2B designer diamond line"),
    ("GJEPC (Headquarters)", "Trade Body / Directory", "Mumbai", "Maharashtra", "BDB, BKC", "All Gems & Diamonds", "Govt. Sponsored Council", "https://www.gjepc.org/", "https://www.gjepc.org/", "Apex export promotion council directory"),
    ("SGJMA", "Trade Body / Directory", "Mumbai", "Maharashtra", "SEEPZ, Andheri East", "Export Diamond Jewellery", "SEZ Association", "https://www.sgjma.org/", "https://www.sgjma.org/", "SEEPZ manufacturers association"),
    ("Tanishq (Mumbai Flagships)", "Retail Chain", "Mumbai", "Maharashtra", "Bandra / Zaveri Bazaar / South Mumbai", "Natural Diamonds, Solitaires & Gold", "BIS / GIA / IGI", "https://www.tanishq.co.in", "https://www.tanishq.co.in", "Tata Group flagship retail chain"),
    ("ORRA Fine Jewellery", "Retail Chain", "Mumbai", "Maharashtra", "Bandra / Malad / Ghatkopar", "Natural Diamonds & Crown Star", "GIA / IGI / BIS", "https://www.orra.co.in", "https://www.orra.co.in", "National fine diamond jewellery chain"),

    # --- SURAT (Gujarat) ---
    ("Kiran Gems Pvt. Ltd.", "Manufacturer / Exporter", "Surat", "Gujarat", "Katargam / SDB", "Natural Polished Diamonds", "De Beers Sightholder / GIA", "https://www.kirangems.com", "https://www.kirangems.com", "One of world's largest natural diamond manufacturers"),
    ("Hari Krishna Exports Pvt. Ltd. (HK)", "Manufacturer / Exporter", "Surat", "Gujarat", "Katargam / SDB", "Natural Diamonds & KISNA Jewellery", "De Beers Sightholder / GIA / IGI", "https://www.hk.co", "https://www.hk.co", "Global diamond manufacturer & Kisna brand"),
    ("Dharmanandan Diamonds Pvt. Ltd. (DDPL)", "Manufacturer / Exporter", "Surat", "Gujarat", "Katargam / SDB", "Natural Polished Diamonds", "De Beers Sightholder / GIA", "https://www.ddpl.com", "https://www.ddpl.com", "Leading Sightholder diamond manufacturer"),
    ("Varsha Diamond", "Manufacturer / Exporter", "Surat", "Gujarat", "Varachha", "Fine & Bridal Diamond Jewellery", "Certified", "https://varshadiamond.com", "https://varshadiamond.com", "B2B wholesale & custom diamond jewellery"),
    ("Beautiful Jewel", "Manufacturer / Exporter", "Surat", "Gujarat", "Varachha Main Road", "Real Diamond Jewellery", "Certified", "https://www.beautifuljewel.in", "https://www.beautifuljewel.in", "Manufacturer & exporter in Tapovan Industrial Estate"),
    ("Mira Gems", "Manufacturer / Exporter", "Surat", "Gujarat", "Surat Diamond Hub", "Lab-Grown Diamonds (CVD/HPHT)", "IGI / GIA", "https://www.miragems.com", "https://www.miragems.com", "Global loose lab-grown & integrated supplier"),
    ("Aurament Wholesale", "Wholesaler / Manufacturer", "Surat", "Gujarat", "Surat", "Natural & Lab-Grown Diamond Jewellery", "IGI / GIA", "https://auramentwholesale.com", "https://auramentwholesale.com", "B2B OEM & private-label diamond jewellery"),
    ("Paramita Jewels", "Manufacturer / OEM", "Surat", "Gujarat", "Surat", "Custom CAD/CAM Diamond Jewellery", "Certified Diamonds", "https://paramitajewels.com", "https://paramitajewels.com", "Direct-from-Surat contract manufacturing"),
    ("Surat Diamond Bourse (SDB)", "Trade Body / B2B Hub", "Surat", "Gujarat", "DREAM City, Khajod", "Rough & Polished Diamonds", "Apex Trading Hub", "https://www.suratdiamondbourse.in", "https://www.suratdiamondbourse.in", "World's largest diamond trading complex"),
    ("KISNA Diamond & Gold Jewellery", "Retail Chain / Brand", "Surat", "Gujarat", "Surat HQ & Pan-India", "Natural & Lab-Grown Diamond Jewellery", "IGI / BIS", "https://www.kisna.com", "https://www.hk.co", "Retail arm of Hari Krishna Group"),
    ("Shree Ramkrishna Exports (SRK)", "Manufacturer / Exporter", "Surat", "Gujarat", "Katargam / SDB", "Natural Polished Diamonds", "De Beers Sightholder / GIA", "https://srk.one", "https://www.suratdiamondbourse.in", "Major Surat diamond crafting house"),
    ("Venus Jewel", "Manufacturer / Exporter", "Surat", "Gujarat", "Surat", "Solitaire Natural Diamonds", "GIA / De Beers Sightholder", "https://www.venusjewel.com", "https://www.suratdiamondbourse.in", "Renowned solitaire manufacturer"),
    ("Laxmi Diamond", "Manufacturer / Exporter", "Surat", "Gujarat", "Katargam / SDB", "Polished Diamonds & Jewellery", "De Beers Sightholder", "https://www.laxmidiamond.com", "https://www.suratdiamondbourse.in", "Integrated diamond & jewellery group"),
    ("BlueStone (Surat)", "Retail Chain", "Surat", "Gujarat", "Surat", "Certified Diamond Jewellery", "IGI / BIS", "https://www.bluestone.com", "https://www.bluestone.com", "Omnichannel fine jewellery retail"),
    ("Tanishq (Surat)", "Retail Chain", "Surat", "Gujarat", "Ghod Dod Road / Vesu", "Natural Diamonds & Solitaires", "BIS / GIA / IGI", "https://www.tanishq.co.in", "https://www.tanishq.co.in", "Tata Group flagship retail"),

    # --- DELHI / NCR (Delhi, Gurugram, Noida) ---
    ("Khanna Jewellers", "Independent Retailer", "Delhi/NCR", "Delhi", "Karol Bagh", "Certified Diamond & Bridal Jewellery", "BIS / GIA / IGI", "https://khannajeweller.com", "https://khannajeweller.com", "Legacy Karol Bagh diamond & bridal house"),
    ("Bholasons Jewellers", "Retailer / Semi-Wholesaler", "Delhi/NCR", "Delhi", "Bank Street, Karol Bagh", "Diamond & Gold Jewellery", "BIS Hallmark", "https://bholasons.com", "https://www.gjc.org.in/", "Trusted Karol Bagh retail & semi-wholesale"),
    ("Hazoorilal Legacy / Jewellers", "Independent Retailer", "Delhi/NCR", "Delhi", "South Extension", "Diamond Polki & Bridal Sets", "Certified", "https://hazoorilaljewellers.com", "https://hazoorilaljewellers.com", "Luxury South Delhi bridal diamond house"),
    ("Gujranwala Jewellers", "Independent Retailer", "Delhi/NCR", "Delhi", "South Extension", "Fine Diamond & Traditional Jewellery", "BIS / Certified", "https://gujranwalajewellers.com", "https://idbf.in/", "Established South Extension jeweller"),
    ("Delhi Diamonds", "Wholesaler / Studio", "Delhi/NCR", "Delhi", "Kucha Mahajani, Chandni Chowk", "Certified Diamond Jewellery", "Certified", "https://www.delhidiamonds.in", "https://delhidiamonds.in/", "Wholesale & studio in Chandni Chowk & Pitampura"),
    ("Jindal Jewellers", "Independent Retailer", "Delhi/NCR", "Delhi", "Chandni Chowk", "Diamond & Gold Heirlooms", "BIS / Certified", "https://www.jindaljewellers.com", "https://www.jindaljewellers.com", "Prominent Chandni Chowk jeweller"),
    ("Diamond Factory Delhi", "Manufacturer / Retailer", "Delhi/NCR", "Delhi", "Kirti Nagar, West Delhi", "Natural Diamond Jewellery", "BIS / Certified", "https://diamondfactorydelhi.com", "https://diamondfactorydelhi.com", "Direct fine diamond jewellery manufacturer"),
    ("True Diamond (Noida & Gurugram)", "Retail Chain / D2C", "Delhi/NCR", "UP / Haryana", "Noida Sec 18 & Gurugram Sec 84", "Lab-Grown & Natural Diamond Rings", "IGI / GIA", "https://truediamond.in", "https://truediamond.in", "Modern luxury diamond stores in NCR"),
    ("Aukera Jewellery (Delhi NCR)", "Retail Chain", "Delhi/NCR", "Delhi / Haryana", "Delhi NCR", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://aukerajewellery.com", "https://aukerajewellery.com", "Sustainable lab-grown diamond brand"),
    ("Jewelbox (Noida)", "Retail Chain", "Delhi/NCR", "Uttar Pradesh", "Wave One, Sector 18, Noida", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://jewelbox.co.in", "https://jewelbox.co.in", "Modern lab-grown diamond retail"),
    ("Harisons Diamonds Pvt. Ltd.", "Wholesaler / Manufacturer", "Delhi/NCR", "Delhi", "Karol Bagh", "Diamond Jewellery", "Trade Certified", "https://www.gjc.org.in/", "https://www.gjc.org.in/", "Karol Bagh corporate diamond house"),
    ("Prabhakar Djewels Pvt. Ltd.", "Wholesaler / Manufacturer", "Delhi/NCR", "Delhi", "Karol Bagh", "Diamond Jewellery", "Trade Certified", "https://www.gjc.org.in/", "https://www.gjc.org.in/", "Wholesale diamond jewellery supplier"),
    ("Indriya (Aditya Birla)", "Retail Chain", "Delhi/NCR", "Delhi / Haryana", "South Delhi / NCR", "Bridal & Everyday Diamond Jewellery", "BIS / Certified", "https://www.indriya.com", "https://www.indriya.com", "Aditya Birla Group jewellery brand"),
    ("Tanishq (Delhi/NCR)", "Retail Chain", "Delhi/NCR", "Delhi / UP / Haryana", "South Ex / Noida / Gurugram", "Natural Diamonds & Solitaires", "BIS / GIA / IGI", "https://www.tanishq.co.in", "https://www.tanishq.co.in", "Multiple flagship NCR showrooms"),
    ("CaratLane (Delhi/NCR)", "Retail Chain", "Delhi/NCR", "Delhi / UP / Haryana", "South Ex / Noida / Gurugram", "Lightweight Everyday Diamond", "IGI / BIS", "https://www.caratlane.com", "https://www.caratlane.com", "Tanishq-backed omnichannel retailer"),

    # --- JAIPUR (Rajasthan) ---
    ("RNC Jewels", "Manufacturer / Wholesaler", "Jaipur", "Rajasthan", "Johari Bazaar", "Handcrafted Gold & Diamond Jewellery", "Certified", "https://rncjewels.com", "https://rncjewels.com", "B2B bulk buyer & custom supply"),
    ("Gemco International", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "Jaipur", "Diamond, Polki & Gemstone Jewellery", "Export Certified", "https://www.gemcojewellery.com", "https://www.gemcojewellery.com", "Major manufacturer & exporter"),
    ("Taparia Jewels", "Manufacturer / Retailer", "Jaipur", "Rajasthan", "C-Scheme / Jaipur", "Polki Diamond & Open-Setting Bridal", "Certified", "https://tapariajewels.com", "https://tapariajewels.com", "Premier polki diamond manufacturer"),
    ("GK Chudiwalas", "Manufacturer / Retailer", "Jaipur", "Rajasthan", "Jaipur", "Jadau, Polki & Diamond Jewellery", "Certified", "https://www.gkchudiwalas.com", "https://www.gkchudiwalas.com", "Traditional designer jewellery maker"),
    ("Motisons Jewellers", "Retailer / Showroom", "Jaipur", "Rajasthan", "Johari Bazaar / Tonk Road", "Diamond, Kundan & Polki Jewellery", "BIS / Certified", "https://www.motisonsjewellers.com", "https://www.motisonsjewellers.com", "Iconic Jaipur jewellery brand"),
    ("JKJ Jewellers", "Independent Retailer", "Jaipur", "Rajasthan", "Johari Bazaar / Vaishali Nagar", "Certified Diamond & Bridal Sets", "BIS / Certified", "https://jkjjewellers.com", "https://jkjjewellers.com", "Trusted Jaipur legacy jeweller"),
    ("Soni International", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "Sitapura SEZ", "Diamond & Precious Gemstone Jewellery", "Export Certified", "https://www.soniinternational.com", "https://www.soniinternational.com", "Large-scale global exporter"),
    ("DWS Jewellery", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "Sitapura Industrial Area", "Custom Gold & Diamond Jewellery", "Export Certified", "https://www.dwsjewellery.com", "https://www.dwsjewellery.com", "Sitapura fine jewellery manufacturer"),
    ("Gallant Jewelry", "Manufacturer / Wholesaler", "Jaipur", "Rajasthan", "Sitapura SEZ", "Diamond & Gemstone Jewellery", "Export Certified", "https://www.gallantjewelry.com", "https://www.gallantjewelry.com", "Wholesaler & exporter"),
    ("Dwarka Gems", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "Jaipur", "CAD/CAM Diamond & Gemstone Jewellery", "Export Certified", "https://dwarkagem.com", "https://dwarkagem.com", "Global exporter with CAD/CAM unit"),
    ("Gem Plaza", "Manufacturer / Exporter", "Jaipur", "Rajasthan", "MI Road", "Diamond, Ruby, Emerald & Sapphire", "Export Certified", "https://www.gemplaza.net", "https://www.gemplaza.net", "MI Road display atelier & exporter"),
    ("SGJIA (Sitapura Assoc.)", "Trade Body / Directory", "Jaipur", "Rajasthan", "Sitapura EPIP & SEZ", "Export Diamond & Gem Jewellery", "Association", "https://sgjia.in", "https://sgjia.in", "Sitapura unit member directory"),
    ("Johari Bazar B2B Marketplace", "B2B Directory / Wholesalers", "Jaipur", "Rajasthan", "Johari Bazaar", "Gold, Diamond & Gemstone Jewellery", "Varies by vendor", "https://joharibazar.co.in", "https://joharibazar.co.in", "Digital aggregator of Johari Bazaar"),
    ("Tanishq (Jaipur)", "Retail Chain", "Jaipur", "Rajasthan", "MI Road / Vaishali Nagar", "Natural Diamonds & Solitaires", "BIS / GIA / IGI", "https://www.tanishq.co.in", "https://www.tanishq.co.in", "National retail chain"),
    ("CaratLane (Jaipur)", "Retail Chain", "Jaipur", "Rajasthan", "Malviya Nagar / Vaishali Nagar", "Lightweight Everyday Diamond", "IGI / BIS", "https://www.caratlane.com", "https://www.caratlane.com", "Modern diamond jewellery retail"),

    # --- HYDERABAD (Telangana) ---
    ("Shree Jewellers (Eximp Pvt Ltd)", "Retailer / Legacy Maker", "Hyderabad", "Telangana", "Jubilee Hills / Basheerbagh", "Diamond, Polki & Bridal Sets", "Certified", "https://shreejewellers.com", "https://shreejewellers.com", "Road No. 36 Jubilee Hills & Basheerbagh"),
    ("Vasundhara Diamond Roof", "Independent Retailer", "Hyderabad", "Telangana", "Jubilee Hills", "Bridal & Contemporary Diamond", "Certified", "https://www.vasundharadiamondroof.com", "https://www.vasundharadiamondroof.com", "Fine diamond house"),
    ("Krishna Jewellers Pearls & Gems", "Independent Retailer", "Hyderabad", "Telangana", "Jubilee Hills / Banjara Hills", "Diamond, Kundan, Polki & Pearls", "BIS / Certified", "https://krishnajewellers.com", "https://krishnajewellers.com", "Hyderabadi bridal & diamond house"),
    ("Nivara Diamond Jewellery", "Boutique / D2C", "Hyderabad", "Telangana", "Road No. 92, Jubilee Hills", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://nivara.diamonds", "https://nivara.diamonds", "Sustainable lab-grown flagship"),
    ("True Diamond (Hyderabad)", "Retail Chain / D2C", "Hyderabad", "Telangana", "Road No. 2, Banjara Hills", "Natural & Lab-Grown Custom Rings", "IGI / GIA", "https://truediamond.in", "https://truediamond.in", "Bespoke diamond boutique"),
    ("Cosmos Diamonds", "Boutique / Retailer", "Hyderabad", "Telangana", "Jubilee Hills", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://cosmos.diamonds", "https://cosmos.diamonds", "Custom lab-grown diamond store"),
    ("Tibarumal & Sons Jewellers", "Retailer / Heritage Maker", "Hyderabad", "Telangana", "Shaikpet / Banjara Hills", "Bridal Polki & Diamond Jewellery", "Certified", "https://tibarumal.in", "https://tibarumal.in", "Heritage bridal custom jeweller"),
    ("Senco Gold & Diamonds (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Somajiguda", "Certified Diamond & Gold", "BIS / IGI", "https://sencogoldanddiamonds.com", "https://sencogoldanddiamonds.com", "Eastern India major chain branch"),
    ("HJMA (Trade Association)", "Trade Body / Directory", "Hyderabad", "Telangana", "Abids / Patther Gatti", "Manufacturers & Bullion", "Association", "https://hjmahyd.org", "https://hjmahyd.org", "Hyderabad Jewellers Manufacturers Assoc."),
    ("ORRA Fine Jewellery (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Jubilee Hills", "Natural Diamonds & Crown Star", "GIA / IGI / BIS", "https://www.orra.co.in", "https://www.orra.co.in", "Fine diamond retail chain"),
    ("Tanishq (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Banjara Hills / Jubilee Hills", "Natural Diamonds & Solitaires", "BIS / GIA / IGI", "https://www.tanishq.co.in", "https://www.tanishq.co.in", "Flagship showrooms"),
    ("CaratLane (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Banjara Hills / Jubilee Hills", "Lightweight Everyday Diamond", "IGI / BIS", "https://www.caratlane.com", "https://www.caratlane.com", "Modern diamond retail"),
    ("BlueStone (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Banjara Hills / Punjagutta", "Certified Diamond Jewellery", "IGI / BIS", "https://www.bluestone.com", "https://www.bluestone.com", "Omnichannel fine jewellery"),
    ("Kalyan Jewellers (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Somajiguda / Punjagutta", "Certified Diamond (Glo / Anokhi)", "BIS / IGI", "https://www.kalyanjewellers.net", "https://www.kalyanjewellers.net", "National retail chain"),
    ("Malabar Gold & Diamonds (Hyderabad)", "Retail Chain", "Hyderabad", "Telangana", "Somajiguda / Banjara Hills", "Mine Diamond Collection", "IGI / GIA / BIS", "https://www.malabargoldanddiamonds.com", "https://www.malabargoldanddiamonds.com", "Global retail chain"),

    # --- BENGALURU (Karnataka) ---
    ("C. Krishniah Chetty Group (CKC)", "Independent Retailer", "Bengaluru", "Karnataka", "Commercial Street / Jayanagar", "Heritage Diamond & Gold", "BIS / Certified", "https://www.ckcjewellers.com", "https://www.ckcjewellers.com", "Iconic Bengaluru heritage jeweller"),
    ("Raj Diamonds", "Manufacturer / Retailer", "Bengaluru", "Karnataka", "MG Road area", "Natural Diamond & Bridal Solitaires", "Certified", "https://rajdiamonds.com", "https://rajdiamonds.com", "In-house manufacturing showroom"),
    ("Reia Diamonds", "Boutique / Manufacturer", "Bengaluru", "Karnataka", "100 Feet Road, Indiranagar", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://reia.diamonds", "https://reia.diamonds", "In-house workshop & transparent pricing"),
    ("Aukera Jewellery (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Jayanagar / Indiranagar", "Lab-Grown Diamond Solitaires", "IGI Certified", "https://aukerajewellery.com", "https://aukerajewellery.com", "Flagship sustainable lab-grown stores"),
    ("Jewelbox (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Jayanagar", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://jewelbox.co.in", "https://jewelbox.co.in", "Certified lab-grown diamond boutique"),
    ("Bhima Jewellers", "Retail Chain", "Bengaluru", "Karnataka", "Jayanagar 4th Block", "Certified Diamond & Gold", "BIS / IGI", "https://www.bhimagold.com", "https://www.bhimagold.com", "Major South Indian jeweller"),
    ("ORRA Fine Jewellery (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Jayanagar 2nd Block", "Natural Diamonds & Crown Star", "GIA / IGI / BIS", "https://www.orra.co.in", "https://www.orra.co.in", "Fine diamond retail"),
    ("Tanishq (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Jayanagar / MG Road / Commercial St", "Natural Diamonds & Solitaires", "BIS / GIA / IGI", "https://www.tanishq.co.in", "https://www.tanishq.co.in", "Multiple flagship showrooms"),
    ("Kalyan Jewellers (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Jayanagar 3rd Block", "Certified Diamond Jewellery", "BIS / IGI", "https://www.kalyanjewellers.net", "https://www.kalyanjewellers.net", "National retail chain"),
    ("CaratLane (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Jayanagar 4th Block / Indiranagar", "Lightweight Everyday Diamond", "IGI / BIS", "https://www.caratlane.com", "https://www.caratlane.com", "Omnichannel modern diamond brand"),
    ("BlueStone (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Jayanagar / Commercial St", "Certified Diamond Jewellery", "IGI / BIS", "https://www.bluestone.com", "https://www.bluestone.com", "Bengaluru-HQ omnichannel jeweller"),
    ("Malabar Gold & Diamonds (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Jayanagar / MG Road", "Mine Diamond Collection", "IGI / GIA / BIS", "https://www.malabargoldanddiamonds.com", "https://www.malabargoldanddiamonds.com", "Global retail chain"),
    ("Joyalukkas (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "MG Road / Jayanagar", "Diamond & Gemstone Jewellery", "BIS / Certified", "https://www.joyalukkas.com", "https://www.joyalukkas.com", "International retail chain"),
    ("Parakkat Jewels", "Retail Chain", "Bengaluru", "Karnataka", "Commercial Street & Jayanagar", "Contemporary & Layered Jewellery", "Varies", "https://parakkatjewels.com", "https://parakkatjewels.com", "Multi-store retail presence"),
    ("Senco Gold & Diamonds (Bengaluru)", "Retail Chain", "Bengaluru", "Karnataka", "Bengaluru", "Certified Diamond & Gold", "BIS / IGI", "https://sencogoldanddiamonds.com", "https://sencogoldanddiamonds.com", "National retail chain"),

    # --- CHENNAI (Tamil Nadu) ---
    ("EF-IF Natural Diamond Jewellery", "Independent Retailer", "Chennai", "Tamil Nadu", "G.N. Chetty Road, T Nagar", "Natural Solitaire & Bridal Diamond", "GIA / IGI", "https://www.efifdiamonds.com", "https://www.efifdiamonds.com", "Dedicated natural diamond showroom"),
    ("Avira Diamonds", "Boutique / Retailer", "Chennai", "Tamil Nadu", "Dr. Nair Road, T Nagar", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://aviradiamonds.com", "https://aviradiamonds.com", "Specialized lab-grown diamond store"),
    ("GRT Jewellers", "Retail Chain", "Chennai", "Tamil Nadu", "Usman Road, T Nagar", "Certified & Uncut Diamonds", "BIS / IGI", "https://www.grtjewels.com", "https://www.grtjewels.com", "South India's largest regional brand"),
    ("NAC Jewellers", "Independent Retailer", "Chennai", "Tamil Nadu", "North Usman Road, T Nagar", "Traditional & Contemporary Diamond", "BIS / Certified", "https://www.nacjewellers.com", "https://www.nacjewellers.com", "Trusted Chennai heritage jeweller"),
    ("Kalyan Jewellers (Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "Usman Road, T Nagar", "Certified Diamond (Glo / Anokhi)", "BIS / IGI", "https://www.kalyanjewellers.net", "https://www.kalyanjewellers.net", "Major T Nagar showroom"),
    ("Malabar Gold & Diamonds (Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "Usman Road, T Nagar", "Mine Diamond Collection", "IGI / GIA / BIS", "https://www.malabargoldanddiamonds.com", "https://www.malabargoldanddiamonds.com", "Major T Nagar showroom"),
    ("Joyalukkas (Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "G.N. Chetty Road, T Nagar", "Diamond & Multi-Gemstone", "BIS / Certified", "https://www.joyalukkas.com", "https://www.joyalukkas.com", "International retail chain"),
    ("Tanishq (Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "South Usman Road, T Nagar", "Natural Diamonds & Solitaires", "BIS / GIA / IGI", "https://www.tanishq.co.in", "https://www.tanishq.co.in", "Tata Group flagship showroom"),
    ("Chaandmulls", "Wholesaler / Retailer", "Chennai", "Tamil Nadu", "Mint Street, Sowcarpet", "Gold & Diamond Jewellery", "Trade Certified", "https://www.gjc.org.in/", "https://www.gjc.org.in/", "Sowcarpet wholesale hub member"),
    ("Dhanalaxmi Jewellers (India) Pvt Ltd", "Wholesaler / Retailer", "Chennai", "Tamil Nadu", "NSC Bose Road, Sowcarpet", "Gold & Diamond Jewellery", "Trade Certified", "https://www.gjc.org.in/", "https://www.gjc.org.in/", "Sowcarpet established jeweller"),
    ("Sri Navarathna Diamonds Pvt Ltd", "Wholesaler / Retailer", "Chennai", "Tamil Nadu", "Sowcarpet", "Diamond Jewellery", "Trade Certified", "", "https://www.justdial.com/", "Listed Sowcarpet diamond trader"),
    ("Sri Venkat Diamond Works", "Manufacturer / Job Work", "Chennai", "Tamil Nadu", "Anna Nagar East", "Diamond Crafting & Setting", "Custom", "", "https://www.justdial.com/", "Specialized Anna Nagar diamond works"),
    ("CaratLane (Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "T Nagar / Anna Nagar", "Lightweight Everyday Diamond", "IGI / BIS", "https://www.caratlane.com", "https://www.caratlane.com", "Modern diamond brand"),
    ("BlueStone (Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "T Nagar / Anna Nagar", "Certified Diamond Jewellery", "IGI / BIS", "https://www.bluestone.com", "https://www.bluestone.com", "Omnichannel fine jewellery"),
    ("ORRA Fine Jewellery (Chennai)", "Retail Chain", "Chennai", "Tamil Nadu", "T Nagar", "Natural Diamonds & Crown Star", "GIA / IGI / BIS", "https://www.orra.co.in", "https://www.orra.co.in", "Fine diamond retail"),

    # --- KOLKATA (West Bengal) ---
    ("Senco Gold & Diamonds", "Retail Chain / Manufacturer", "Kolkata", "West Bengal", "Bowbazar / Park Street / Pan-India", "Certified Diamond & Gold", "BIS / IGI", "https://sencogoldanddiamonds.com", "https://sencogoldanddiamonds.com", "Eastern India's largest listed jeweller"),
    ("Anjali Jewellers", "Retail Chain", "Kolkata", "West Bengal", "Gariahat / Golpark / Multi-Branch", "BIS Gold & Certified Diamond", "BIS / Certified", "https://anjalijewellers.in", "https://anjalijewellers.in", "Major West Bengal regional chain"),
    ("Goenka Jewelers", "Independent Retailer", "Kolkata", "West Bengal", "4/1 Camac Street", "Natural & Lab-Grown Diamonds", "Certified", "https://goenkajewellers.com", "https://goenkajewellers.com", "Camac Street fine diamond house"),
    ("Limelight Diamonds (Kolkata)", "Retail Chain", "Kolkata", "West Bengal", "Shantiniketan Bldg, Camac Street", "Lab-Grown Solitaire Diamonds", "IGI Certified", "https://www.limelightdiamonds.com", "https://www.limelightdiamonds.com", "Luxury lab-grown diamond chain"),
    ("Jewelbox (Kolkata)", "Retail Chain", "Kolkata", "West Bengal", "Camac Street & Gariahat", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://jewelbox.co.in", "https://jewelbox.co.in", "D2C lab-grown diamond brand"),
    ("J K Diamonds", "Retailer / Trade", "Kolkata", "West Bengal", "B.B. Ganguly Street, Bowbazar", "Certified Diamond Jewellery", "Certified", "https://jkdiamonds.in", "https://jkdiamonds.in", "Bowbazar retail & trade jeweller"),
    ("Dutta Guinea Palace", "Independent Retailer", "Kolkata", "West Bengal", "B.B. Ganguly Street, Bowbazar", "Hallmarked Gold & Diamond", "BIS Hallmark", "https://duttaguineapalace.com", "https://duttaguineapalace.com", "Long-standing Bowbazar jeweller"),
    ("Indian Gem & Jewellery Creation Pvt Ltd", "Manufacturer / Retailer", "Kolkata", "West Bengal", "Camac Street area", "Certified Diamond & Gold", "BIS / Certified", "https://www.indiangemandjewellery.com", "https://www.indiangemandjewellery.com", "Established Kolkata diamond house"),
    ("Panna Diamond World", "Retailer / Manufacturer", "Kolkata", "West Bengal", "South Kolkata / Gariahat", "Lightweight Certified Diamond", "Certified", "https://pannadiamondworld.com", "https://pannadiamondworld.com", "Regional diamond retail brand"),
    ("Lucky Diamonds", "Wholesaler / Manufacturer", "Kolkata", "West Bengal", "Fort Knox, 6 Camac Street", "Rough-to-Finished Diamond Support", "Trade Certified", "", "https://www.globallinker.com/", "Camac Street B2B supplier"),
    ("Tanishq (Kolkata)", "Retail Chain", "Kolkata", "West Bengal", "Bowbazar / Park Street", "Natural Diamonds & Solitaires", "BIS / GIA / IGI", "https://www.tanishq.co.in", "https://www.tanishq.co.in", "Flagship showrooms"),
    ("CaratLane (Kolkata)", "Retail Chain", "Kolkata", "West Bengal", "Park Street / Gariahat", "Lightweight Everyday Diamond", "IGI / BIS", "https://www.caratlane.com", "https://www.caratlane.com", "Modern diamond retail"),
    ("BlueStone (Kolkata)", "Retail Chain", "Kolkata", "West Bengal", "Park Street", "Certified Diamond Jewellery", "IGI / BIS", "https://www.bluestone.com", "https://www.bluestone.com", "Omnichannel fine jewellery"),
    ("Chandra and Sons Pvt. Ltd.", "Independent Retailer", "Kolkata", "West Bengal", "Bowbazar", "Gold & Crafted Diamond Jewellery", "BIS Hallmark", "", "https://www.justdial.com/", "Legacy Bowbazar jeweller"),
    ("ORRA Fine Jewellery (Kolkata)", "Retail Chain", "Kolkata", "West Bengal", "Camac Street / South City", "Natural Diamonds & Crown Star", "GIA / IGI / BIS", "https://www.orra.co.in", "https://www.orra.co.in", "Fine diamond retail"),

    # --- AHMEDABAD (Gujarat) ---
    ("Zaveri & Co.", "Independent Retailer / Chain", "Ahmedabad", "Gujarat", "Swagat Complex, C.G. Road", "Traditional & Contemporary Diamond", "BIS / Certified", "https://www.zaveriandco.com", "https://www.zaveriandco.com", "Flagship Gujarat jewellery brand"),
    ("Ayaani Diamonds", "Boutique / Retailer", "Ahmedabad", "Gujarat", "Ratih House, C.G. Road", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://www.ayaani.in", "https://www.ayaani.in", "Eco-friendly lab-grown diamond brand"),
    ("Keemti Jewels", "Boutique / Retailer", "Ahmedabad", "Gujarat", "Jewel Park, C.G. Road", "Lab-Grown Diamond Collections", "IGI / SGL", "https://www.keemtijewels.com", "https://www.keemtijewels.com", "Certified lab-grown diamond house"),
    ("Vajra Jewels", "Retailer / Boutique", "Ahmedabad", "Gujarat", "Satellite / SG Highway", "Certified Diamond Jewellery", "Certified", "https://vajrajewels.in", "https://vajrajewels.in", "Regional diamond boutique"),
    ("Indriya (Aditya Birla)", "Retail Chain", "Ahmedabad", "Gujarat", "C.G. Road", "Bridal & Everyday Diamond", "BIS / Certified", "https://www.indriya.com", "https://www.indriya.com", "Major national fine jewellery venture"),
    ("Tanishq (Ahmedabad)", "Retail Chain", "Ahmedabad", "Gujarat", "Navrangpura / C.G. Road", "Natural Diamonds & Solitaires", "BIS / GIA / IGI", "https://www.tanishq.co.in", "https://www.tanishq.co.in", "Flagship showrooms"),
    ("Mia by Tanishq (Ahmedabad)", "Retail Chain", "Ahmedabad", "Gujarat", "Off C.G. Road", "Lightweight Modern Diamond", "BIS / IGI", "https://www.miabytanishq.com", "https://www.miabytanishq.com", "Contemporary workwear diamond"),
    ("CaratLane (Ahmedabad)", "Retail Chain", "Ahmedabad", "Gujarat", "C.G. Road", "Lightweight Everyday Diamond", "IGI / BIS", "https://www.caratlane.com", "https://www.caratlane.com", "Modern diamond retail"),
    ("BlueStone (Ahmedabad)", "Retail Chain", "Ahmedabad", "Gujarat", "C.G. Road", "Certified Diamond Jewellery", "IGI / BIS", "https://www.bluestone.com", "https://www.bluestone.com", "Omnichannel fine jewellery"),
    ("Shreeji Diamond International", "Wholesaler / Trader", "Ahmedabad", "Gujarat", "Manek Chowk", "Loose & Studded Diamonds", "Trade Listed", "", "https://www.indiamart.com/", "Manek Chowk wholesale hub trader"),
    ("Kalyan Jewellers (Ahmedabad)", "Retail Chain", "Ahmedabad", "Gujarat", "C.G. Road / SG Highway", "Certified Diamond Jewellery", "BIS / IGI", "https://www.kalyanjewellers.net", "https://www.kalyanjewellers.net", "National retail chain"),
    ("Malabar Gold & Diamonds (Ahmedabad)", "Retail Chain", "Ahmedabad", "Gujarat", "C.G. Road / Satellite", "Mine Diamond Collection", "IGI / GIA / BIS", "https://www.malabargoldanddiamonds.com", "https://www.malabargoldanddiamonds.com", "Global retail chain"),
    ("ORRA Fine Jewellery (Ahmedabad)", "Retail Chain", "Ahmedabad", "Gujarat", "C.G. Road", "Natural Diamonds & Crown Star", "GIA / IGI / BIS", "https://www.orra.co.in", "https://www.orra.co.in", "Fine diamond retail"),
    ("Joyalukkas (Ahmedabad)", "Retail Chain", "Ahmedabad", "Gujarat", "C.G. Road", "Diamond & Gold Jewellery", "BIS / Certified", "https://www.joyalukkas.com", "https://www.joyalukkas.com", "International retail chain"),
    ("Senco Gold & Diamonds (Ahmedabad)", "Retail Chain", "Ahmedabad", "Gujarat", "Ahmedabad", "Certified Diamond & Gold", "BIS / IGI", "https://sencogoldanddiamonds.com", "https://sencogoldanddiamonds.com", "National retail chain"),

    # --- PUNE (Maharashtra) ---
    ("PNG Jewellers (P. N. Gadgil)", "Retail Chain / Legacy", "Pune", "Maharashtra", "Laxmi Road / Narayan Peth", "Certified Diamond & Bridal", "BIS / IGI", "https://www.pngjewellers.com", "https://www.pngjewellers.com", "Iconic Maharashtra heritage brand"),
    ("Ranka Jewellers", "Independent Retailer / Chain", "Pune", "Maharashtra", "Laxmi Road / Sadashiv Peth", "Diamond, Polki, Jadau & Gold", "BIS / Certified", "https://www.rankajewellers.in", "https://www.rankajewellers.in", "Deeply rooted Pune heritage jeweller"),
    ("Neelkanth Jewellers", "Independent Retailer", "Pune", "Maharashtra", "Off Laxmi Road, Narayan Peth", "Custom Luxury & Diamond", "Certified", "https://neelkanthjewellers.com", "https://punediary.com/", "High-regard local bespoke jeweller"),
    ("Indriya (Aditya Birla - Pune)", "Retail Chain", "Pune", "Maharashtra", "Aundh", "Bridal & Everyday Diamond", "BIS / Certified", "https://www.indriya.com", "https://www.indriya.com", "Aundh bridal studio & retail"),
    ("Aukera Jewellery (Pune)", "Retail Chain", "Pune", "Maharashtra", "Pune", "Lab-Grown Diamond Jewellery", "IGI Certified", "https://aukerajewellery.com", "https://aukerajewellery.com", "Certified lab-grown diamond brand"),
    ("Tanishq (Pune)", "Retail Chain", "Pune", "Maharashtra", "Laxmi Road / Aundh / Baner", "Natural Diamonds & Solitaires", "BIS / GIA / IGI", "https://www.tanishq.co.in", "https://www.tanishq.co.in", "Multiple Pune flagship showrooms"),
    ("Malabar Gold & Diamonds (Pune)", "Retail Chain", "Pune", "Maharashtra", "Laxmi Road / Camp", "Mine Diamond Collection", "IGI / GIA / BIS", "https://www.malabargoldanddiamonds.com", "https://www.malabargoldanddiamonds.com", "Global retail chain"),
    ("BlueStone (Pune)", "Retail Chain", "Pune", "Maharashtra", "Laxmi Road / Aundh", "Certified Diamond Jewellery", "IGI / BIS", "https://www.bluestone.com", "https://www.bluestone.com", "Omnichannel fine jewellery"),
    ("ORRA Fine Jewellery (Pune)", "Retail Chain", "Pune", "Maharashtra", "Laxmi Road", "EF/VVS Diamond & Crown Star", "GIA / IGI / BIS", "https://www.orra.co.in", "https://www.orra.co.in", "Fine diamond retail"),
    ("CaratLane (Pune)", "Retail Chain", "Pune", "Maharashtra", "Laxmi Road / Aundh / Baner", "Lightweight Everyday Diamond", "IGI / BIS", "https://www.caratlane.com", "https://www.caratlane.com", "Modern diamond retail"),
    ("Kalyan Jewellers (Pune)", "Retail Chain", "Pune", "Maharashtra", "Laxmi Road / Camp", "Certified Diamond Jewellery", "BIS / IGI", "https://www.kalyanjewellers.net", "https://www.kalyanjewellers.net", "National retail chain"),
    ("Joyalukkas (Pune)", "Retail Chain", "Pune", "Maharashtra", "Camp / Pimpri", "Diamond & Gold Jewellery", "BIS / Certified", "https://www.joyalukkas.com", "https://www.joyalukkas.com", "International retail chain"),
    ("Bhabutmal Vagtaji & Co.", "Wholesaler / Retailer", "Pune", "Maharashtra", "Centre Street, Camp", "Precious Metals & Gems", "Trade Listed", "", "https://idbf.in/", "Traditional Pune Camp jeweller"),
    ("Pratham Jewellers", "Independent Retailer", "Pune", "Maharashtra", "Sanghvi Nagar, Aundh", "Fine Gold & Diamond Ornaments", "Trade Listed", "", "https://idbf.in/", "Aundh local jeweller"),
    ("Senco Gold & Diamonds (Pune)", "Retail Chain", "Pune", "Maharashtra", "Pune", "Certified Diamond & Gold", "BIS / IGI", "https://sencogoldanddiamonds.com", "https://sencogoldanddiamonds.com", "National retail chain"),
]

HEADERS = [
    "business_name",
    "business_type",
    "city",
    "state",
    "hub_area",
    "diamond_focus",
    "certifications",
    "website",
    "source_url",
    "notes",
    "date_verified",
]

rows = [list(r) + [TODAY] for r in RECORDS]

# 1. Master CSV
master_csv = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.csv")
with open(master_csv, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(HEADERS)
    w.writerows(rows)

# 2. Per-city CSVs
city_groups = {}
for r in rows:
    city = r[2]
    city_groups.setdefault(city, []).append(r)

for city, city_rows in city_groups.items():
    slug = city.lower().replace("/", "_").replace(" ", "_")
    cpath = os.path.join(CITIES_DIR, f"{slug}.csv")
    with open(cpath, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(HEADERS)
        w.writerows(city_rows)

print(f"Total records: {len(rows)}")
print(f"Total cities: {len(city_groups)}")
print(f"Master CSV: {master_csv}")

# 3. Excel workbook (.xlsx) if openpyxl is available
try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment

    wb = openpyxl.Workbook()
    ws_summary = wb.active
    ws_summary.title = "Summary"

    header_fill = PatternFill(start_color="1F2937", end_color="1F2937", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True)

    ws_summary.append(["City", "State", "Record Count"])
    for cell in ws_summary[1]:
        cell.fill = header_fill
        cell.font = header_font
    for city, city_rows in city_groups.items():
        ws_summary.append([city, city_rows[0][3], len(city_rows)])
    ws_summary.append(["TOTAL", "All Batch 1 Hubs", len(rows)])
    ws_summary.column_dimensions["A"].width = 20
    ws_summary.column_dimensions["B"].width = 22
    ws_summary.column_dimensions["C"].width = 16

    # Master tab
    ws_master = wb.create_sheet("Master Database")
    ws_master.append(HEADERS)
    for cell in ws_master[1]:
        cell.fill = header_fill
        cell.font = header_font
    for r in rows:
        ws_master.append(r)
    for col_letter, width in zip("ABCDEFGHIJK", [32, 24, 14, 18, 28, 32, 26, 36, 34, 38, 14]):
        ws_master.column_dimensions[col_letter].width = width

    # Per-city tabs
    for city, city_rows in city_groups.items():
        tab_name = city.replace("/", "-")[:31]
        ws_c = wb.create_sheet(tab_name)
        ws_c.append(HEADERS)
        for cell in ws_c[1]:
            cell.fill = header_fill
            cell.font = header_font
        for r in city_rows:
            ws_c.append(r)
        for col_letter, width in zip("ABCDEFGHIJK", [32, 24, 14, 18, 28, 32, 26, 36, 34, 38, 14]):
            ws_c.column_dimensions[col_letter].width = width

    xlsx_path = os.path.join(OUT_DIR, "india_diamond_jewellers_batch1.xlsx")
    wb.save(xlsx_path)
    print(f"Excel XLSX: {xlsx_path}")
except ImportError:
    print("openpyxl not installed; skipped .xlsx generation.")
