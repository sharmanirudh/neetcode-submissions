class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.follows = defaultdict(set)
        self.twcount = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.twcount += 1
        twcount = self.twcount
        self.tweets[userId].append((twcount, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        following = self.follows[userId]
        maxheap = [(-tc, tid) for uid in following for (tc, tid) in self.tweets[uid][-10:]]
        maxheap.extend([(-tc, tid) for (tc, tid) in self.tweets[userId][-10:]])
        heapq.heapify(maxheap)
        feed = []
        for i in range(10):
            if not maxheap:
                break
            feed.append(heapq.heappop(maxheap)[1])
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        try:
            self.follows[followerId].remove(followeeId)
        except KeyError:
            pass
