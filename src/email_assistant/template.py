def parse_email(email_dict:dict):
    return (email_dict["from"], email_dict["to"], email_dict["subject"], email_dict["thread"])

