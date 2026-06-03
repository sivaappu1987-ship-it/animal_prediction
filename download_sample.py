import os
import urllib.request
import ssl

ssl._create_default_https_context = ssl._create_unverified_context

classes = ['Butterfly', 'Cat', 'Chicken', 'Cow', 'Dog', 'Elephant', 'Horse', 'Sheep', 'Spider', 'Squirrel']
base_dir = os.path.dirname(__file__)
dataset_dir = os.path.join(base_dir, 'dataset')

# Sample image URLs for each class
urls = {
    'Butterfly': ['https://upload.wikimedia.org/wikipedia/commons/thumb/3/3d/Fesoj_-_Papilio_machaon_%28by%29.jpg/320px-Fesoj_-_Papilio_machaon_%28by%29.jpg',
                  'https://upload.wikimedia.org/wikipedia/commons/thumb/1/1d/Monarch_Butterfly_Danaus_plexippus_On_Sunflower_3264px.jpg/320px-Monarch_Butterfly_Danaus_plexippus_On_Sunflower_3264px.jpg'],
    'Cat': ['https://upload.wikimedia.org/wikipedia/commons/thumb/4/4d/Cat_November_2010-1a.jpg/320px-Cat_November_2010-1a.jpg',
            'https://upload.wikimedia.org/wikipedia/commons/thumb/b/b6/Felis_catus-cat_on_snow.jpg/320px-Felis_catus-cat_on_snow.jpg'],
    'Chicken': ['https://upload.wikimedia.org/wikipedia/commons/thumb/8/84/Chicken_in_profile.jpg/320px-Chicken_in_profile.jpg',
                'https://upload.wikimedia.org/wikipedia/commons/thumb/1/18/Hahn_im_Freien.jpg/320px-Hahn_im_Freien.jpg'],
    'Cow': ['https://upload.wikimedia.org/wikipedia/commons/thumb/0/0c/Cow_female_black_white.jpg/320px-Cow_female_black_white.jpg',
            'https://upload.wikimedia.org/wikipedia/commons/thumb/2/22/Fleckvieh_cow_in_field_02.jpg/320px-Fleckvieh_cow_in_field_02.jpg'],
    'Dog': ['https://upload.wikimedia.org/wikipedia/commons/thumb/d/d9/Collage_of_Nine_Dogs.jpg/320px-Collage_of_Nine_Dogs.jpg',
            'https://upload.wikimedia.org/wikipedia/commons/thumb/9/90/Labrador_Retriever_portrait.jpg/320px-Labrador_Retriever_portrait.jpg'],
    'Elephant': ['https://upload.wikimedia.org/wikipedia/commons/thumb/3/37/African_Bush_Elephant.jpg/320px-African_Bush_Elephant.jpg',
                 'https://upload.wikimedia.org/wikipedia/commons/thumb/b/bf/African_Elephant_%28Loxodonta_africana%29_male_%2813624856284%29.jpg/320px-African_Elephant_%28Loxodonta_africana%29_male_%2813624856284%29.jpg'],
    'Horse': ['https://upload.wikimedia.org/wikipedia/commons/thumb/d/d4/M%C3%A9rens_horse_in_the_snow.jpg/320px-M%C3%A9rens_horse_in_the_snow.jpg',
              'https://upload.wikimedia.org/wikipedia/commons/thumb/8/85/Horse_of_a_different_color.jpg/320px-Horse_of_a_different_color.jpg'],
    'Sheep': ['https://upload.wikimedia.org/wikipedia/commons/thumb/1/1a/Sheep_in_New_Zealand.jpg/320px-Sheep_in_New_Zealand.jpg',
              'https://upload.wikimedia.org/wikipedia/commons/thumb/5/52/Domestic_Sheep.jpg/320px-Domestic_Sheep.jpg'],
    'Spider': ['https://upload.wikimedia.org/wikipedia/commons/thumb/8/87/Argiope_bruennichi_05.jpg/320px-Argiope_bruennichi_05.jpg',
               'https://upload.wikimedia.org/wikipedia/commons/thumb/c/cd/Tegenaria_domestica_20110825_141604_6981.JPG/320px-Tegenaria_domestica_20110825_141604_6981.JPG'],
    'Squirrel': ['https://upload.wikimedia.org/wikipedia/commons/thumb/8/83/Eastern_Grey_Squirrel.jpg/320px-Eastern_Grey_Squirrel.jpg',
                 'https://upload.wikimedia.org/wikipedia/commons/thumb/e/e0/Sciurus_vulgaris_-_Nuremberg.jpg/320px-Sciurus_vulgaris_-_Nuremberg.jpg']
}

for c in classes:
    class_dir = os.path.join(dataset_dir, c)
    os.makedirs(class_dir, exist_ok=True)
    for i, url in enumerate(urls[c]):
        path = os.path.join(class_dir, f"{i}.jpg")
        if not os.path.exists(path):
            try:
                urllib.request.urlretrieve(url, path)
                print(f"Downloaded {c} image {i}")
            except Exception as e:
                print(f"Failed to download {url}: {e}")

print("Sample dataset created successfully!")
