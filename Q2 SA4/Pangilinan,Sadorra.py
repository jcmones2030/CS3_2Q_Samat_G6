#Sadorra, Chloe Gabrielle P.
#Pangilinan, Kim Nicole B.

class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []
     
    #Saves new song into playlist  
    def add(self, song):
        self.songs.append(song)
     
    #Finds song in playlist   
    def getBy(self, title):
        for song in self.songs:
            if song.title.lower() == title.lower():
                return song
        return None
    
    #Finds all songs in playlist
    def getAll(self):
        return self.songs
        
    #Removes song in playlist
    def removeBy(self, title):
        for song in self.songs:
            if song.title.lower() == title.lower():
                self.songs.remove(song)
                return True
        return False
    
    #Counts the items (number of songs) in playlist
    def count(self):
        return len(self.songs)
