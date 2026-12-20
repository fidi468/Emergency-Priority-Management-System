import time
class Song:
    def __init__(self, song_id, name, artist):
        self.id = song_id
        self.name = name
        self.artist = artist
class Node:
    def __init__(self, song):
        self.data = song
        self.next = None
        self.prev = None
class Playlist:
    def __init__(self):
        self.head = None
        self.last = None
        self.count = 0
    def add_song(self, song_id, name, artist):
        song = Song(song_id, name, artist)
        new_node = Node(song)
        if self.head is None:
            self.head = new_node
            self.last = new_node
        else:
            self.last.next = new_node
            new_node.prev = self.last
            self.last = new_node
        self.count += 1
    def search_song(self, song_id):
        current = self.head
        while current is not None:
            if current.data.id == song_id:
                return current.data
            current = current.next
        return None
    def delete_song(self, song_id):
        current = self.head
        while current is not None:
            if current.data.id == song_id:
                if current.prev is None:
                    self.head = current.next
                else:
                    current.prev.next = current.next
                if current.next is None:
                    self.last = current.prev
                else:
                    current.next.prev = current.prev

                self.count -= 1
                return True
            current = current.next
        return False
    def display_playlist(self):
        current = self.head

        while current is not None:
            print(current.data.id, current.data.name,
                  current.data.artist)
            current = current.next
    def count_songs(self):
        return self.count
def run_experiment(n):
    playlist = Playlist()
    start = time.perf_counter()
    for i in range(n):
        playlist.add_song(i, "Song_" + str(i),
                          "Artist_" + str(i))
    insert_time = (time.perf_counter() - start) * 1000
    target_id = n // 2
    start = time.perf_counter()
    playlist.search_song(target_id)
    search_time = (time.perf_counter() - start) * 1000
    start = time.perf_counter()
    playlist.delete_song(target_id)
    delete_time = (time.perf_counter() - start) * 1000

    print(f"{n:<15}{insert_time:<15.3f}"
          f"{search_time:<15.3f}{delete_time:<15.3f}")
print("Element sayi   Insert (ms)   Search (ms)   Delete (ms)")

run_experiment(100)
run_experiment(1000)
run_experiment(10000)
