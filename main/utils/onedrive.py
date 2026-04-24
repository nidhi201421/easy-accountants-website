def upload_to_onedrive(file_path, file_name):
    print("Fake upload to OneDrive:", file_name)

    return {
        "webUrl": f"http://localhost:8000/media/tax_pdfs/{file_name}"
    }