import feature_extractor as fe

def main():
    url=input("Enter your URL: ")
    result=fe.extract_features(url)
    print(result)

if __name__ == "__main__":
    main()