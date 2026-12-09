from pydantic_settings import BaseSettings, SettingsConfigDict
# pydantic_settings -this allows us to define settings as python attributes and automatically load the variables from the environment variables 

# SettingsConfigDict - lets us configure how the Pydantic settings behave , for example we can tell it to read .env file 


class Settings (BaseSettings):
# model_config  is a special configuration attribute that Pydantic recoganise, it tells it how to behave 
# settings configdict() is basically an object that pydentic provides to specify the setting-loading behaviour
    model_config = SettingsConfigDict(
        env_file = ".env", # tells pydentic to look for a file named .env in the directory that we are working in 
        env_file_encoding = "utf-8" # this is a character encoding that is used to read the file, utf-8 is basically used as it supports wide-language characters
    
    )
    neo4j_uri :str = "bolt://localhost:7687"
    neo4j_username :str = "neo4j"
    neo4j_passowrd :str = "password"
    neo4j_database :str = "neo4j"

# by this point the code knows what configs it needs, where to look for them and what the credentials are to connect to the neo4j DB


settings = Settings()







