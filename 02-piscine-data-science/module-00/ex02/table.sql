DROP TABLE IF EXISTS data_2022_dec;



CREATE TABLE data_2022_dec (
    event_time TIMESTAMPTZ ,
    event_type TEXT,
    product_id INTEGER,
    price NUMERIC(10 , 2 ),
    user_id BIGINT,
    user_session UUID
);


\copy data_2022_dec FROM '/home/mlakhdar/piscine-for-datascience/module-00/subject/customer/data_2022_dec.csv' WITH (FORMAT csv , HEADER true);
