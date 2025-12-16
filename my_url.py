# "https://httpbin.org/delay/10"


def my_url():
    """For this to work: docker run -p 80:80 kennethreitz/httpbin"""
    return "http://localhost:80/drip?duration=10&numbytes=1000"
    #return "http://localhost:80/delay/10"
