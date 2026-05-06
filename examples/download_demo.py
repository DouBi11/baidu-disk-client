import os
from baidu_disk_client import BaiduDiskClient


client = BaiduDiskClient(
    app_name=os.environ["BAIDU_APP_NAME"],
    app_id=os.environ["BAIDU_APP_ID"],
    app_key=os.environ["BAIDU_APP_KEY"],
    secret_key=os.environ["BAIDU_SECRET_KEY"],
    sign_key=os.environ["BAIDU_SIGN_KEY"],
    grant_code=os.environ["BAIDU_GRANT_CODE"],
)

save_path = "download"
remote_file = "remote_file"
client.download_one_file(remote_file,save_path)