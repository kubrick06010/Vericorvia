# Versions are pinned so that a result refers to exact code.
FROM php:8.2-cli-alpine@sha256:f3a0714a115a032a080de9d1d7d09c4d9e414c25a8b9bdb49c6028a8d0474eb5
# bgERP files (GPL-3) are fetched at build time, not redistributed here.
ADD --checksum=sha256:2b54a84d3b6c7ee330c3e0658e6b2971967a39fb36fbae8bb806c553fa6728bd https://raw.githubusercontent.com/bgerp/bgerp/e4e8f90f8958864ed2c75ac2c180395e73c4d25f/payment/ParserIso20022.class.php /bgerp/
ADD --checksum=sha256:6236a26731d13d7b83b011fd53ea1d3f0e3a54cac06b48888982fe57b00a08e8 https://raw.githubusercontent.com/bgerp/bgerp/e4e8f90f8958864ed2c75ac2c180395e73c4d25f/payment/XmlParser.class.php /bgerp/
ADD --checksum=sha256:dfbf8b1b82d82b6d47b7d2999da57bbc6fd8b896493c373f8f13d7dfc85e93cf https://raw.githubusercontent.com/bgerp/bgerp/e4e8f90f8958864ed2c75ac2c180395e73c4d25f/payment/ImportFiles.class.php /bgerp/
ENV BGERP_COMMIT=e4e8f90f8958864ed2c75ac2c180395e73c4d25f
ENTRYPOINT ["php", "/experiment/bgerp_probe.php"]
