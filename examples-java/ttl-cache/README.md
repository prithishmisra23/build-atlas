# Java TTL + LRU cache

Dependency-free Java 17+ implementation combining expiration with access-order LRU eviction.

## Run

```sh
javac -d out src/main/java/TtlLruCache.java src/test/java/TtlLruCacheTest.java
java -cp out TtlLruCacheTest
```

Expiration is lazy: expired entries are removed on reads or when the cache is purged during writes/size checks. The cache is synchronized and process-local; it is not a distributed cache and does not provide background cleanup.
