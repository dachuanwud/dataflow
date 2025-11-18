
import json
import re
import shutil
import sys
import traceback
import zipfile
from pathlib import Path

from config import fuel_data_path
from fuel.api_client import client as base_data_api
from model.model import ResponseModel
from service.config_service import config_service
from service.data_service import download_daily_and_preprocess_data, download_full_and_preprocess_data
from utils.constant import product_list, is_debug
from utils.log_kit import get_logger

# 初始化日志记录器
logger = get_logger()


def get_data_fetch_full():
    product_url_dict = {}
    for product_name in product_list:
        res = base_data_api.get_hist_download_link(product_name)
        if res.status_code == 200:
            data = res.json()['data']
            if data and ('url' in data):
                product_url_dict[product_name] = data['url']
            else:
                logger.error(f'获取下载链接失败: {data}')
        else:
            logger.error(f'获取下载链接失败 {res.status_code}')

    # 下载
    download_full_and_preprocess_data(product_url_dict)

    return ResponseModel.ok(data=list(product_url_dict.keys()))

if __name__ == '__main__':
    get_data_fetch_full()