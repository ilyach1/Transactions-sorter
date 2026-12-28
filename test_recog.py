import easyocr

reader = easyocr.Reader(['en'], gpu=False) # this needs to run only once to load the model into memory

result = (reader.readtext("img.png", detail=0, paragraph=True))

print(result)