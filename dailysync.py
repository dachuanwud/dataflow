#!/opt/anaconda3/envs/select/bin/python

from service.data_service import download_daily_and_preprocess_data

def main():
    download_daily_and_preprocess_data()

if __name__ == '__main__':
    main()