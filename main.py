import httpx
from bs4 import BeautifulSoup

url = "https://www.swimmingresults.org/individualbest/personal_best.php?mode=A&tiref=1270192"


def extract_table_data(course):

    if course == "long course":
        course = 0
    else:
        course = 1

    try:
        response = httpx.get(url)
        response_html = response.text
        soup = BeautifulSoup(response_html, "html.parser")
        tables = soup.find_all("table", id="rankTable")
        records = tables[0].find_all("tr")


        array = []

        
        for record in records:

            times = record.find("td", class_="tdrank_right")
            if times != None:
                times = times.text.strip()

            racetd = record.find("td", class_="tdrank_left")
            if racetd != None:
                race = racetd.find("a")
                race = race.text

                # print(f"Race: {race}, Time: {times}")


                array.append([race, times])

        print(array)


    except Exception as e:
        print(f"An error occurred: {e}")


    # for record in records:
    #     print(record.prettify())


if __name__ == "__main__":
    extract_table_data("short course")