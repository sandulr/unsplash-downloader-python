import requests
import os
import io
from PIL import Image

my_list = []

def download_image(download_path, url, file_name):
    try:
        my_list.append(url)#image_content = requests.get(url).content
        #print(my_list)#image_file = io.BytesIO(image_content)
        #image = Image.open(image_file)
        #file_path = download_path + file_name

        #with open(file_path, "wb") as f:
            #image.save(f, "JPEG")
        
        print('Success')
    except Exception as e:
        print("Failed - ", e)
        pass

class Unsplash:
    def __init__(self, search_term,per_page=98,quality="regular"):
        self.search_term = search_term
        self.per_page = per_page
        self.page = 0
        self.quality = quality
        self.headers = {
            "Accept":	"text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
            "Accept-Encoding":	"gzip, deflate, br",
            "Accept-Language":	"en-US,en;q=0.5",
            "Host":	"unsplash.com",
            "User-Agent":	"Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:80.0) Gecko/20100101 Firefox/80.0"
        }
    
    def set_url(self):
        return f"https://unsplash.com/napi/search/photos/?query={self.search_term}&xp=&per_page={self.per_page}&page={self.page}"

    def make_request(self):
        url = self.set_url()
        return requests.request("GET",url, headers=self.headers)

    def get_data(self):
        self.data = self.make_request().json()

    def save_path(self, name):
        download_dir = 'unsplash'
        if not os.path.exists(download_dir):
            os.mkdir(download_dir)
        return f"{os.path.join(os.path.realpath(os.getcwd()), download_dir, name)}.jpg"

    def download(self, url, name):
        filepath = self.save_path(name)
        download_image("unsplash/", url, f"{name}.jpg")

    def Scrapper(self, pages):
        for page in range(0, pages+1):
            self.make_request()
            self.get_data()
            for item in self.data["results"]:
                name = item['id']
                url = item['urls'][self.quality]
                self.download(url, name)
            self.page+=1

if __name__ == "__main__":
    scrapper = Unsplash("cars")
    scrapper.Scrapper(720)
    textfile = open("a_file.txt", "w")
    for element in my_list:
        textfile.write(element + ",")
    textfile.close()