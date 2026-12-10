"""Facts for the On Road Property concept. Sources: onroadproperty.co.uk (zh and /en pages), Dec 2026.

Listings: the 'buyer' page (買家專頁) of the official site. Photo-to-listing matching follows the
order of the page and the photo file names (wa5a, bl8a, m24a ...); confirm with the business.
"""

PHONE = "0161 938 3579"
TEL = "+441619383579"
MOBILE = "07391 212922"
WA_NUM = "447391212922"
WA = "https://wa.me/" + WA_NUM
EMAIL = "ask@onroadproperty.co.uk"
OFFICIAL = "https://www.onroadproperty.co.uk/"
OFFICIAL_EN = "https://www.onroadproperty.co.uk/en"
UXC = "https://ux-circles.com/professionals"
BASE = "https://uxcircles.github.io/onroadproperty/"
YT = "https://www.youtube.com/watch?v=44mQUV5tiBw"
FB = "https://www.facebook.com/onroadppt"
IG = "https://www.instagram.com/onroadproperty/"
COMPANY = "14116990"
PRS = "PRS032784"
ICO = "ZB334856"

# (outcode, place_en, place_zh, beds, type_en, type_zh, price, sold, year, note_en, note_zh, img)
HOMES = [
    ("WA4", "Warrington", "Warrington", 3, "detached bungalow", "獨立平房", 320000, False, None, "Built-in garage, large bedrooms", "內置車房，睡房寬敞", "home-wa4"),
    ("BL8", "Bury", "Bury", 2, "end terrace", "尾排屋", 250000, False, 2024, "Walk to schools and the supermarket", "步行可達中小學及超市", "home-bl8-a"),
    ("CW1", "Crewe", "Crewe", 4, "detached with garage", "獨立屋連車房", 325000, False, 2021, "Minutes by car to Crewe station", "駕車數分鐘到 Crewe 火車站", "home-cw1-a"),
    ("WA5", "Great Sankey, Warrington", "Warrington Great Sankey", 3, "semi-detached", "半獨立屋", 325000, False, 2023, "936 sq ft, 3 minutes' walk to the shops", "936 呎，步行 3 分鐘到超市", "home-wa5-a"),
    ("WA5", "Great Sankey, Warrington", "Warrington Great Sankey", 4, "semi-detached", "半獨立屋", 329000, False, 2008, "1,463 sq ft, walk to the station", "1,463 呎，步行可達火車站", "home-wa5-b"),
    ("M1", "Carding Building, Manchester", "曼城市中心 Carding Building", 1, "apartment", "公寓", 240000, False, 2020, "7.5% yield, quiet courtyard view", "回報 7.5%，內園景觀", "home-m1"),
    ("M4", "Victoria House, Manchester", "曼城市中心 Victoria House", 2, "apartment", "公寓", 267000, False, 2024, "Mid-to-high floor, concierge", "中高層，設禮賓服務", "home-m4-a"),
    ("M9", "North Manchester", "北曼城", 2, "apartment with parking", "公寓連車位", 110000, False, 2006, "Let at £800 a month, 8.7% yield", "連租約，月租 £800，回報 8.7%", "home-m9"),
    ("M3", "three60, Deansgate", "Deansgate three60", 1, "apartment", "公寓", 265000, True, 2024, "City centre, 24-hour concierge", "市中心，24 小時禮賓", "home-m3"),
    ("M27", "Swinton", "Swinton", 3, "detached", "獨立屋", 275000, True, 2000, "Newly decorated, ready to move in", "新裝修，即買即住", "home-m27"),
    ("BL6", "Lostock", "Lostock", 3, "detached", "獨立屋", 309000, True, 2022, "Bright corner plot", "角落屋，光猛", "home-bl6"),
    ("WA5", "Great Sankey, Warrington", "Warrington Great Sankey", 4, "detached with garage", "獨立屋連車房", 450000, True, 2021, "1,580 sq ft", "1,580 呎大屋", "home-wa5-c"),
    ("BL8", "Bury", "Bury", 4, "detached with garage", "獨立屋連車房", 445000, True, 2024, "Near primary and secondary schools", "鄰近中小學", "home-bl8-b"),
    ("M43", "Droylsden", "Droylsden", 3, "semi-detached", "半獨立屋", 330000, True, 2024, "Near the Metrolink and good schools", "近 Metrolink，校網好", "home-m43-a"),
    ("M28", "Mosley Common", "Mosley Common", 3, "semi-detached", "半獨立屋", 320000, True, 2022, "By the V1/V2 busway", "鄰近 V1/V2 巴士站", "home-m28"),
    ("CW1", "Crewe", "Crewe", 3, "semi-detached", "半獨立屋", 209995, True, 2022, "Walk to the supermarket", "步行可達超市", None),
    ("M43", "Droylsden", "Droylsden", 3, "semi-detached", "半獨立屋", 330000, True, 2024, "Near the Metrolink", "鄰近 Metrolink", None),
    ("WN7", "Leigh", "Leigh", 4, "detached", "獨立屋", 355000, True, 2023, "Open views front and back", "前後開揚，私隱度高", None),
    ("M43", "Droylsden", "Droylsden", 3, "semi-detached", "半獨立屋", 329000, True, 2024, "Spacious living and dining room", "客飯廳闊落", None),
    ("M26", "Radcliffe", "Radcliffe", 3, "detached", "獨立屋", 270000, True, None, "Conservatory, separate kitchen", "玻璃屋，獨立廚房", "home-m26"),
    ("WN3", "Wigan", "Wigan", 3, "townhouse", "Townhouse", 195000, True, 2007, "Three floors, three bathrooms", "3 層 3 房 3 廁", "home-wn3"),
    ("M24", "Middleton", "Middleton", 3, "townhouse", "Townhouse", 250000, True, 2005, "Garage reached from inside", "可從屋內進入車房", "home-m24"),
    ("WN7", "Leigh", "Leigh", 2, "semi-detached", "半獨立屋", 198000, True, 2023, "Next to Parsonage retail park", "毗鄰 Parsonage 購物公園", "home-wn7"),
    ("M4", "Manchester city centre", "曼城市中心", 2, "apartment", "公寓", 250000, True, 2024, "High floor, near the station", "高層，近火車站及輕鐵站", "home-m4-b"),
    ("WA5", "Warrington", "Warrington", 4, "detached with garage", "獨立屋連車房", 398000, True, 2024, "School catchment suited to children", "校區適合學童", "home-wa5-d"),
    ("WN2", "Wigan", "Wigan", 3, "detached", "獨立屋", 240000, True, 2023, "Corner plot, windows on two sides", "角落屋，兩邊有窗", "home-wn2"),
    ("M40", "North Manchester", "北曼城", 4, "semi-detached", "半獨立屋", 275000, True, 2014, "Two bathrooms plus a downstairs WC", "兩浴室加地下客廁", "home-m40"),
    ("BL8", "Bury", "Bury", 3, "semi-detached", "半獨立屋", 244995, True, 2014, "Near schools and the supermarket", "鄰近中小學及超市", "home-bl8-c"),
    ("WA14", "Altrincham", "Altrincham", 4, "townhouse with garage", "Townhouse 連車房", 495000, True, 2015, "Three floors, sought-after schools", "3 層 4 廁，熱門校區", "home-wa14"),
]

# Developers whose logos appear on the official 'developer' page
DEVELOPERS = ["Barratt Homes", "Barratt London", "Bellway", "Berkeley", "Bovis Homes", "Countryside", "David Wilson Homes",
              "Elan Homes", "Keepmoat", "Linden Homes", "Miller Homes", "Northstone", "Redrow", "Renaker", "Salboy",
              "Select Property", "Taylor Wimpey"]
