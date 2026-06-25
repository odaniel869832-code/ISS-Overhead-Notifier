import requests
import datetime as dt
import smtplib
import time

MY_LAT = 6.339861
MY_LONG = 6.846361
MY_EMAIL = "odaniel869832@gmail.com"
MY_PASSWORD = "***************"
def is_iss_overhead():
    try:
        iss_res = requests.get(url="http://api.open-notify.org/iss-now.json")
        iss_res.raise_for_status()
    except requests.exceptions.ConnectionError:
        print("Connection Error")
    else:
        iss_data = iss_res.json()["iss_position"]
        iss_latitude =float(iss_data["latitude"])
        iss_longitude = float(iss_data["longitude"])
        if MY_LAT-5<= iss_latitude <= MY_LAT+5 and MY_LONG-5<= iss_longitude <= MY_LONG+5:
            return True
        return False
def is_night():
    parameters = {
        "lat":MY_LAT,
        "lng":MY_LONG,
        "formatted":0
    }
    res = requests.get("https://api.sunrise-sunset.org/json", params=parameters)
    res.raise_for_status()
    data = res.json()
    sunrise = int(data["results"]["sunrise"].split("T")[1].split(":")[0])
    sunset = int(data["results"]["sunset"].split("T")[1].split(":")[0])
    time_now = dt.datetime.now()
    if time_now.hour >= sunset or time_now.hour <= sunrise:
        return True
    return False
while True:
    time.sleep(6)
    print("checking if iss overhead")
    if is_iss_overhead() and is_night():
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as connection:
            connection.login(user=MY_EMAIL, password=MY_PASSWORD)
            connection.sendmail(from_addr=MY_EMAIL, to_addrs="nielsu44@gmail.com", msg=f"Subject:Look Up 👆🏿 \n\nThe ISS right above you in the sky")
            print("message sent")

