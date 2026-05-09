
# import numpy as np
# import cv2
# from tensorflow.keras.models import load_model
# from tensorflow.keras.preprocessing import image

# # load model
# model = load_model("room_model.h5")

# classes = ["bedroom", "classroom", "livingroom"]

# # 🔹 USER INPUT
# #img_path = input("Enter image path: ")

# # load image
# img = image.load_img(img_path, target_size=(224,224))
# img_array = image.img_to_array(img) / 255.0
# img_array = np.expand_dims(img_array, axis=0)

# img_cv = cv2.imread(img_path)
# img_cv = cv2.resize(img_cv, (200,200))

# gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)

# # brightness
# brightness = np.mean(gray)

# # edges
# edges = cv2.Canny(gray,50,150)
# edge_count = np.sum(edges)/255
# edge_density = edge_count/(200*200)

# #texture
# laplacian=cv2.Laplacian(gray,cv2.CV_64F)
# texture=np.var(laplacian)

# #blur
# blur=cv2.Laplacian(gray,cv2.CV_64F).var()

# # prediction
# prediction = model.predict(img_array)

# result = classes[np.argmax(prediction)]
# confidence = np.max(prediction)

# print("\nPrediction:", result)
# print("Confidence:", confidence)






# class-based extra
def get_suggestions(result,brightness,edge_density,texture,blur):
    suggestions=[]

    if result == "bedroom":
            suggestions.append("Improving your bedroom doesn’t always require a big budget—small, smart changes can make a huge difference.💫👀")
            if brightness < 60:
                    suggestions.append("Upgrade lighting 💡 Use warm lights instead of harsh white ones. Add a bedside lamp , LED strip lights, or fairy lights for a cozy vibe.✅")
            elif brightness > 80:
                    suggestions.append("your bedroom feels too bright , it can look harsh and uncomfortable 😖 instead of cozy 😌. Use warm white bulbs (yellow tone) instead of cool white. Warm light instantly softens the room.✅")

            if edge_density > 0.15:
                    suggestions.append(" Room looks cluttered : Declutter first ✅ Start by removing unnecessary items. A clean space instantly feels bigger and more relaxing.")
            else:
                    suggestions.append(" Room looks clean 👍 , Bring in plants Indoor plants (real or artificial) make the room feel fresh and lively.✅")

            if texture > 500:
                    suggestions.append("Improve bedding Get clean, well-fitted bedsheets and pillow covers. Neutral or pastel colors make the room look calm and aesthetic.✅")
            else:
                suggestions.append("Your Room looks smooth and clean ✅ but still Improve bedding Get clean, well-fitted bedsheets and pillow covers. Neutral or pastel colors make the room look calm and aesthetic.")

            if blur < 50:
                suggestions.append("Image is blurry 😭")
                suggestions.append("Please retake the image")
            suggestions.append("Add a mirror 🪞, Mirrors make the room look brighter.😎")
            suggestions.append("Organize smartly Use shelves, storage boxes, or under-bed storage to keep things neat.✅")
            suggestions.append("Personal touch Add things that reflect your personality—books, gadgets, or hobby items.✅")


    elif result == "classroom":
            suggestions.append("Classroom environment—focused on learning, comfort, and student engagement 👨‍🎓👨‍💻")
            if brightness < 90:
                    suggestions.append("Lighting is too dim ❌ Students may face problem, SO , must need to Improve lighting. 💡")
            elif brightness > 170:
                    suggestions.append("Your Room feels too bright 😖 , Turn off some lights near windows during daytime , Avoid placing lights directly above the board 💡")

            if edge_density > 0.20:
                    suggestions.append("Room looks too cluttered ❌ Keep the Classroom clean and clutter-free ✅ also Arrange desks properly so all students can see the board Clearly 👨‍🎓👨‍💻")
            else:
                suggestions.append("Room looks clean 👍 but you can also Arrange desks properly so all students can see the board Clearly 👨‍🎓👨‍💻 ")

            if texture > 500:
                suggestions.append("If a classroom has too much texture (too many patterns, rough surfaces, busy walls), it can distract students. ❌")
                suggestions.append("Remove extra textured objects (limit boards) , Keep walls mostly plain (avoid heavy textured paint or wallpapers) ✅")
            else:
                suggestions.append("Room looks smooth and clean ✅ but still Arrange desks neatly to reduce visual Cutters for the best look 🔥")

            if blur < 50:
                suggestions.append("Image is blurry 😭")
                suggestions.append("please retake the image")
            suggestions.append("Ensure desks and chairs are arranged properly 🪑")
            suggestions.append("Add charts, formulas, maps, or key concepts ✅")




    elif result == "livingroom":
           suggestions.append("Here are best suggestions for a living room interior—clean, stylish, and comfortable 💫👀")
           if brightness < 70:
                suggestions.append("Room is too dark ❌ Must need to Improve lighting 💡 Use warm lighting for a cozy feel 😎 ")
           elif brightness > 170:
                suggestions.append("Room looks Too bright🌞 Need to Adjust lighting balance 💡 Use warm lighting for a cozy feel 😎 ")

           if edge_density > 0.10:
                suggestions.append("Room looks cluttered ❌ Keep it clean & organized 👍 , Keep storage smart(shelves , cabineta , hidden storage)✅ Also Keep only Essential items.")
           else:
                suggestions.append("Room looks clean 👍 Still Add a soft rug/carpets for texture and comfort 🔥 ")

           if texture > 500:
                suggestions.append("living room has too much texture (too many patterns, rough materials, heavy decor), it can feel cluttered and overwhelming.❌ The goal is to balance and simplify it. ")
                suggestions.append(" So, Remove extra textured items (rugs, throws, cushions)✅")
           else:
                suggestions.append("Your room looks smooth and clean 👍 still Use a stylish center table (wood, glass, or marble). ✅")
   
           if blur < 50:
                suggestions.append("image is blurry😭")
                suggestions.append("please retake the image")
           suggestions.append("Decorate walls with artwork, frames, or a statement piece 🎨")
           suggestions.append("Add layered lighting💡 (ceiling light + lamps + LED strips)✅")
           suggestions.append("Hang curtains that match the color theme 👍")
    return suggestions 

