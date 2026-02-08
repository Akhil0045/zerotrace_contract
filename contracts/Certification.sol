// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

contract Certification {
    struct Certificate {
        string device_serial;
        string device_model;
        string destruction_method;
        string ipfs_hash;
    }

    mapping(string => Certificate) public certificates;
    event certificateGenerated(string certificate_id);
    error CertificateAlreadyExists(string message);
    error CertificateDoesNotExist(string message);

    function generateCertificate(
        string memory _certificate_id,
        string memory _device_serial,
        string memory _device_model,
        string memory _destruction_method,
        string memory _ipfs_hash
    ) public {
        // Check if certificate with the given ID already exists
        if (bytes(certificates[_certificate_id].ipfs_hash).length != 0) {
            revert CertificateAlreadyExists("Certificate with this ID already exists");
        }

        // Create the certificate
        Certificate memory cert = Certificate({
            device_serial: _device_serial,
            device_model: _device_model,
            destruction_method: _destruction_method,
            ipfs_hash: _ipfs_hash
        });

        // Store the certificate in the mapping
        certificates[_certificate_id] = cert;

        // Emit an event
        emit certificateGenerated(_certificate_id);
    }

    function getCertificate(
        string memory _certificate_id
    )
        public
        view
        returns (
            string memory _device_serial,
            string memory _device_model,
            string memory _destruction_method,
            string memory _ipfs_hash
        )
    {
        Certificate memory cert = certificates[_certificate_id];

        // Check if the certificate with the given ID exists
        if (bytes(certificates[_certificate_id].ipfs_hash).length == 0) {
            revert CertificateDoesNotExist("Certificate with this ID does not exist");
        }

        // Return the values from the certificate
        return (
            cert.device_serial,
            cert.device_model,
            cert.destruction_method,
            cert.ipfs_hash
        );
    }

    function isVerified(
        string memory _certificate_id
    ) public view returns (bool) {
        return bytes(certificates[_certificate_id].ipfs_hash).length != 0;
    }
}
