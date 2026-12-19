
import { createPdfToolkit } from 'pdfstudio';

const pdfToolkit = await createPdfToolkit();

const lockFile = document.getElementById('lockFile');
const lockPassword = document.getElementById('lockPassword');
const lockButton = document.getElementById('lockButton');

const unlockFile = document.getElementById('unlockFile');
const unlockPassword = document.getElementById('unlockPassword');
const unlockButton = document.getElementById('unlockButton');

const status = document.getElementById('status');

function downloadPDF(bytes, filename) {
    const blob = new Blob([bytes], { type: 'application/pdf' });
    const url = URL.createObjectURL(blob);

    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    link.click();

    setTimeout(() => URL.revokeObjectURL(url), 1000);
}

lockButton.addEventListener('click', async () => {
    try {
        const file = lockFile.files[0];
        const password = lockPassword.value;

        if (!file) {
            alert('Please select a PDF file.');
            return;
        }

        if (!password || password.length < 4) {
            alert('Password must contain at least 4 characters.');
            return;
        }

        lockButton.disabled = true;
        status.textContent = 'Locking your PDF...';

        const lockedPDF = await pdfToolkit.lock(file, {
            userPassword: password,
            ownerPassword: password,
            keyLength: 256
        });

        downloadPDF(lockedPDF, 'raycalc-locked.pdf');

        status.textContent = 'PDF locked successfully!';
    } catch (error) {
        status.textContent = 'Error: ' + error.message;
    } finally {
        lockButton.disabled = false;
    }
});

unlockButton.addEventListener('click', async () => {
    try {
        const file = unlockFile.files[0];
        const password = unlockPassword.value;

        if (!file) {
            alert('Please select a PDF file.');
            return;
        }

        if (!password) {
            alert('Please enter the existing PDF password.');
            return;
        }

        unlockButton.disabled = true;
        status.textContent = 'Unlocking your PDF...';

        const unlockedPDF = await pdfToolkit.unlock(file, {
            password: password
        });

        downloadPDF(unlockedPDF, 'raycalc-unlocked.pdf');

        status.textContent = 'PDF unlocked successfully!';
    } catch (error) {
        status.textContent =
            'Could not unlock PDF. Check the password or file.';
    } finally {
        unlockButton.disabled = false;
    }
});
