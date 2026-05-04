from urllib.parse import urljoin
import json
from db import insert_data

# load JSON data
with open("keyword-pizza-swiggy.json","r",encoding="utf-8") as f:
    data1 = json.load(f)

finalobject =[]

# base URLs
HotelBaseUrl = "https://www.swiggy.com/city/ahmedabad/"
baseurl = "https://media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto,h_600/"

# get main card data
card = data1.get("data").get("cards")[1]

for item in card.get("groupedCard").get("cardGroupMap").get("DISH").get("cards"):

    # check valid item
    if item.get("card").get("card").get("info"):

        info = item.get("card").get("card").get("info")
        rest = item.get("card").get("card").get("restaurant").get("info")

        # price convert (paise → rupees)
        p = info.get("price")
        price = (p/100 if p else 0)

        # rating & reviews
        r = info.get("ratings").get("aggregatedRating").get("rating")
        rv = info.get("ratings").get("aggregatedRating").get("ratingCountV2")
        reivew = str(rv) if rv else ""

        # restaurant URL
        rurl = rest.get("slugs").get("restaurant")+"-rest"+rest.get("id")

        # delivery time
        minTime = item.get("card").get("card").get("restaurant").get("info").get("sla").get("minDeliveryTime")
        maxTime = item.get("card").get("card").get("restaurant").get("info").get("sla").get("maxDeliveryTime")

        # discount & offer
        if item.get("card").get("card").get("restaurant").get("info").get("aggregatedDiscountInfoV3"):
            discount1 = item.get("card").get("card").get("restaurant").get("info").get("aggregatedDiscountInfoV3").get("subHeader")

        finalprice = (info.get("price") or info.get("price",0)) / 100   

        if item.get("card").get("card").get("restaurant").get("info").get("aggregatedDiscountInfoV3"):
            offer = item.get("card").get("card").get("restaurant").get("info").get("aggregatedDiscountInfoV3").get("header")

        # safe rating convert
        try:
            rating = float(r) if r else 0.0
        except:
            rating = 0.0

        # store final data
        finalobject.append({
            "hotel_name" : rest.get("name"),
            "hotel_url" : urljoin(HotelBaseUrl,rurl),
            "Item_name" : info.get("name"),
            "Price" : price,
            "IsVeg" : bool(info.get("isVeg")),
            "Rating" : rating,
            "Review" : reivew,
            "ImageUrl" : urljoin(baseurl, info.get("imageId")),
            "MinimumTime" : minTime,
            "maxTime" : maxTime,
            "discount": discount1,
            "offer" : offer,
            "final_price" : finalprice
        })
    
# insert into DB
for data in finalobject:
    insert_data(data)