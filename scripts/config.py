class Covid_DB:
    db_credentials = {
        "dbname": "regcovid_omop",
        "server": "dOHDSIPostgreSQL.isciiides.es",
        "port": "5432",
        "user": "mario.pascual",
        "password": "reGc0v1DomOPap1",
    }
    API_BASE_URL = "http://ohdsiwebapi.isciiides.es:8080/WebAPI/"


class CORIS_DB:
    db_credentials = {
        "dbname": "dbcoris_omopv531",
        "server": "172.23.1.34",
        "port": "5432",
        "user": "postgres",
        "password": "S1gaeebsf#7P",
    }
    API_BASE_URL = "http://172.23.1.42:8080/WebAPI/"


class MEPRAM_SEPSIS_PRE:
    db_credentials = {
        "dbname": "db_mepram",
        "server": "dOHDSIPostgreSQL.isciiides.es",
        "port": "5432",
        "user": "mepram_admin",
        "password": "NoyQBmR1AMy.",
    }
    api_token = "570D63B651BFA8D5800DC98964E4BEDE"
    base_url = "https://redcap.pre.isciii.es/api/"


class DB_MEPRAM_PRIVILEGED:
    db_credentials = {
        "dbname": "db_mepram",
        "server": "dOHDSIPostgreSQL.isciiides.es",
        "port": "5432",
        "user": "mepram_admin",
        "password": "NoyQBmR1AMy.",
    }
    api_token = "F99221323E4BAD577042677687CAC238"
    base_url = "https://redcap.isciii.es/api/"


class DB_MEPRAM_CONSULTA:
    db_credentials = {
        "dbname": "db_mepram",
        "server": "dOHDSIPostgreSQL.isciiides.es",
        "port": "5432",
        "user": "mepram_consulta",
        "password": "eoMISGFV8ljE.",
    }
    api_token = "A754E85F2F3A90124689FA5D0DD41823"
    base_url = "https://redcap.pre.isciii.es/api/"


class MEPRAM_SEPSIS_PRE_MARIO:
    db_credentials = {
        "dbname": "db_mepram",
        "server": "172.23.1.34",
        "port": "5432",
        "user": "postgres",
        "password": "S1gaeebsf#7P",
    }
    api_token = "570D63B651BFA8D5800DC98964E4BEDE"
    base_url = "https://redcap.pre.isciii.es/api/"
