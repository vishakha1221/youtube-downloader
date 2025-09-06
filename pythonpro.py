#Link = https://www.youtube.com/watch?v=C3wD964Ljnw
#yt = https://ibb.co/ZJPLsGF

from tkinter import *
from pytube import YouTube
import os

def Searchresol(searchEntry):
    url = searchEntry.get()
    Videolist(url)  # Videolist function calling

# Videolist function Definition
def Videolist(videoURL):
    global var, videos, streamList, videoLabel
    videoURL = str(videoURL)
    try:
        # Creating the object that stores information about the video
        video = YouTube(videoURL)

        # Updating video title label
        videoLabel.config(text=video.title)

        # Getting streams
        streamList = video.streams.filter(progressive=True)
        # Getting only resolution
        videos = [stream.resolution for stream in streamList]
        
        # Updating dropdown menu
        var.set("Choose resolution")
        res_menu = OptionMenu(root, var, *videos)
        res_menu.config(width=20, font=("Arial", 12))
        res_menu.place(relx=0.5, rely=0.5, anchor=CENTER)
    except:
        videoLabel.config(text="Connection Error!", fg="red")

def Downloader(videoURL):
    global var, videoLabel
    videoURL = str(videoURL)
    try:
        # Creating the object that stores information about the video
        video1 = YouTube(videoURL)

        # Getting selected dropdown resolution
        selected_res = var.get()
        stream = video1.streams.filter(progressive=True, res=selected_res).first()

        # Downloading the video of the selected resolution
        stream.download(os.getcwd())  # Saves in the current working directory

        # Displaying success message
        success_msg = Label(root, text="SUCCESSFULLY DOWNLOADED!", font=("Arial", 14), bg="white", fg="green")
        success_msg.place(relx=0.5, rely=0.9, anchor=CENTER)
    except Exception as e:
        videoLabel.config(text=f"Error: {str(e)}", fg="red")

# Globally declared variables
videos = []
streamList = []

# Creating Tkinter window
root = Tk()
root.title("YouTube Downloader")
root.geometry("640x750")
root.configure(bg="white")

# Centering Elements
var = StringVar(root)

# Adding logo of YouTube
logo = PhotoImage(file="YouTube.png")
logo_label = Label(root, image=logo, bg="white")
logo_label.place(relx=0.5, rely=0.1, anchor=CENTER)

# Taking link from the user
video_label = Label(root, text="Video Link:", font=("Arial", 14), bg="white")
video_label.place(relx=0.25, rely=0.2, anchor=CENTER)
link_entry = Entry(root, borderwidth=2, width=50, font=("Arial", 12))
link_entry.place(relx=0.5, rely=0.3, anchor=CENTER)

# Search resolution button
search_button = Button(root, text="Search", width=10, font=("Arial", 12), bg="blue", fg="white",
                       command=lambda: Searchresol(link_entry))
search_button.place(relx=0.5, rely=0.4, anchor=CENTER)

# Label for video title and resolution
videoLabel = Label(root, text="", font=("Arial", 14), bg="white", fg="blue")
videoLabel.place(relx=0.5, rely=0.6, anchor=CENTER)

# Download button
download_button = Button(root, text="Download", width=10, font=("Arial", 12), bg="green", fg="white",
                         command=lambda: Downloader(link_entry.get()))
download_button.place(relx=0.5, rely=0.7, anchor=CENTER)

root.mainloop()


"""  from tkinter import*
from pytube import YouTube

def Searchresol(searchEntry):
    url = searchEntry.get()
    Videolist(url) #Videolist function calling
    
# Videolist function Definition
def Videolist(videoURL):                            
    global var,videos,streamList
    global root
    videoURL = str(videoURL)
    try:
        #creating the object that stores information about the video
        video = YouTube(videoURL)
        videoLabel = Label(root,text=video.title, font=20, fg='blue')
        videoLabel.grid(row=4, column=0,columnspan=3)

        #Getting streams
        streamList = video.streams.filter(progressive=True) 
        #Getting only resolution
        videos = [stream.resolution for stream in streamList]
    except:
        print("Connection Error !")

    # create dropdown menu 
    var.set("Choose resolution")
    res = OptionMenu(root,var, *videos)
    res.grid(row=5,column=0, pady=30, padx=20)
  
def Downloader(videoURL):
    global var
    videoURL = str(videoURL)
    try:
        #creating the object that stores information about the video
        video1 = YouTube(videoURL)

        #getting selected dropdown resolution
        item1 = var.get()
        item = video1.streams.filter(progressive=True, type="video", res=item1)   

        #downloading the video of selected resolution
        item[0].download()

        #displaying message :- 'successfully downloaded'
        msg = Label(root, text = 'SUCCESSFULLY DOWNLOADED !', font = 'arial 15',bg='white',
                    fg='maroon')
        msg.grid(row=8,column=1,columnspan=4,pady=30,padx=20)
    except:
        print("Some Error in Download !")

# Globally declared variables
videos = []
streamList = []

#creating tkinker window
root = Tk()
root.title("YouTube Downloader")
root.geometry("640x750")

#for dropdown
var = StringVar(root)

#Adding logo of youtube
logo = PhotoImage(file="YouTube.png")
Label(root, image=logo).grid(row=0,column=0,columnspan=3)

#taking Link from the user
VideoLink = Label(root,text="Video Link: ",font=20)
VideoLink.grid(row=1,column=0, pady=30, padx=20)
LinkEntry = Entry(root,borderwidth=0,width=50)
LinkEntry.grid(row=1,column=1, pady=30, padx=20)

#Searchresol Function calling in command attribute and creating button for search resolution
SearchButton = Button(root,text="Search", width=10,command=lambda :Searchresol(LinkEntry))
SearchButton.grid(row=1, column=2, pady=30, padx=20)

videoLabel = Label(root,text="Available Resolutions and Video Title is: ", font=30)
videoLabel.grid(row=2, column=0,columnspan=3)

# Downloader Function Calling for download
DownloadButton = Button(root, text="Download", width=10, bg="green", fg="white",command=lambda:Downloader(LinkEntry.get()))
DownloadButton.grid(row=6, column=0, columnspan=3, pady=30, padx=20)

root.mainloop()"""